import AVFoundation
import UIKit

/// A finished film, straight from its GitHub release. Whatever happens, a picture stays on the screen: a new player is laid under the old one,
/// and the old one goes only when the new one shows its picture. So opening, opening again after a stall, and the next film are one and the same.
@MainActor final class Cinema: ObservableObject, Sounding {
    struct Film: Decodable {
        let id: String, url: URL, s: Double, units: [Unit]
        struct Unit: Decodable { let id: String, at: Double, length: Double; init(from d: Decoder) throws { var c = try d.unkeyedContainer(); id = try c.decode(String.self); at = try c.decode(Double.self); length = try c.decode(Double.self) } }
    }
    enum End: String { case left, time, failed, finale }
    static let films = Place.json("films.json", [Film].self) ?? []

    @Published private(set) var playing = true
    @Published private(set) var time: Double              // the second of the film
    @Published private(set) var slow = false
    @Published private(set) var end: End?
    @Published private(set) var cover: UIImage?           // the painting that covers a wait
    @Published private(set) var title = ""
    @Published private(set) var verse = ""
    @Published private(set) var tag: Int?                 // from the text, inferred or imagined; only on pause
    @Published var scrub: Double? { didSet { if let s = scrub { Task { await describe(s, painted: true) } } } }
    private(set) var film: Int
    let screen = Screen(), until: (film: Int, s: Double)?

    private var front: AVPlayer?, coming: AVPlayer?, spare: (film: Int, player: AVPlayer)?
    private var opening: Task<Void, Never>?, clock: Task<Void, Never>?, shown = "", words = "", ready = false
    private var spot = -1.0, loaded = 0.0, moved = Date(), heard = Date(), fresh = Date(), stalls = 0, asked = Date()

    init(film: Int, at s: Double, until: (film: Int, s: Double)?) { self.film = film; time = s; self.until = until }

    /// First the painting, then the film. Returns when there is something to show.
    func start() async {
        Log.note("film: asked for \(name) at \(time.short)"); try? LockScreen.shared.take(self, film: true)
        await describe(time, painted: true); go(film, time)
        clock = Task { while !Task.isCancelled { look(); try? await Task.sleep(for: .milliseconds(250)) } }
    }

    func close(_ why: End) {
        guard end == nil else { return }
        opening?.cancel(); clock?.cancel(); for p in [front, coming, spare?.player] { p?.pause() }; coming = nil; spare = nil; playing = false; end = why
        LockScreen.shared.leave(self); Log.note("film: closed (\(why.rawValue)) at \(time.short) of \(name)")
    }

    func play() { guard end == nil, !playing else { return }; playing = true; moved = Date(); tag = nil; (coming ?? front)?.play(); post() }
    func pause() { guard end == nil, playing else { return }; playing = false; (coming ?? front)?.pause(); let s = time; Task { await describe(s) }; post() }
    func skip(_ way: Int) { // an episode
        let L = Self.films[film].units, j = L.lastIndex { $0.at <= time } ?? 0
        if way < 0, time - L[j].at > 5 { go(film, L[j].at + 0.05) } else if L.indices.contains(j + way) { go(film, L[j + way].at + 0.05) } else if let n = beside(way) { go(n, 0) }
    }
    /// The painting before or after, as the arrows on the page do.
    func step(_ way: Int) {
        Task {
            let (u, t, j) = try await place(time), e = try await Story.episode(u), L = Self.films[film].units, i = e.shot(t) + way
            if e.shots.indices.contains(i) { await jump(max(begin, L[j].at + e.shots[i].from + 0.05)) }
            else if L.indices.contains(j + way) { await jump(way > 0 ? L[j + 1].at + 0.05 : L[j].at - 1.5) }
            else if let n = beside(way) { go(n, way > 0 ? 0 : Self.films[n].s - 6) }
        }
    }
    /// To a second of this film, with its painting in front until the film is there.
    func jump(_ s: Double) async { let s = min(max(0, s), Self.films[film].s - 0.5); await describe(s, painted: true); scrub = nil; go(film, s) }

    // MARK: players

    private var name: String { Self.films[film].id }
    private var begin: Double { Self.films[film].units[0].at + 1.5 }
    private func beside(_ way: Int) -> Int? { // the Story and the Companion are two rows
        let n = film + way; return Self.films.indices.contains(n) && Self.films[n].id.prefix(5) == Self.films[film].id.prefix(5) ? n : nil
    }

    private func make(_ f: Int) -> AVPlayer {
        // GitHub sends the films as "application/octet-stream", so the player is told what they are
        let p = AVPlayer(playerItem: AVPlayerItem(asset: AVURLAsset(url: Place.film(Self.films[f].url), options: [AVURLAssetOverrideMIMETypeKey: "video/mp4"])))
        p.audiovisualBackgroundPlaybackPolicy = .continuesIfPossible; return p
    }

    private func go(_ f: Int, _ s: Double, fresh again: Bool = false) {
        opening?.cancel(); film = f; time = s; moved = Date(); heard = moved; asked = moved; ready = false
        let p: AVPlayer
        if !again, let q = spare, q.film == f { p = q.player } else if !again, coming == nil, let q = front, (q.currentItem?.asset as? AVURLAsset)?.url == Place.film(Self.films[f].url), q.currentItem?.status == .readyToPlay { p = q } else { p = make(f) }
        spare = nil; if p !== front { front?.pause() }; if let c = coming, c !== p { c.pause(); screen.remove(c) }
        coming = p; screen.lay(p); opening = Task { await bring(p, s) }
    }

    private func bring(_ p: AVPlayer, _ s: Double) async {
        do {
            while p.currentItem?.status != .readyToPlay {
                if let e = p.currentItem?.error { throw e }
                try await Task.sleep(for: .milliseconds(40))
            }
            let opened = Date().timeIntervalSince(asked); ready = true
            if s > 0.05 || p.currentTime().seconds > 0.05 { _ = await p.seek(to: CMTime(seconds: s, preferredTimescale: 600), toleranceBefore: .zero, toleranceAfter: .zero) }
            try Task.checkCancellation(); let from = p.currentTime().seconds, still = Date(); if playing { p.play() }
            while !(screen.shows(p) && (p.currentTime().seconds > from + 0.08 || !playing && Date().timeIntervalSince(still) > 0.4)) { try await Task.sleep(for: .milliseconds(30)) }
            if let old = front, old !== p { screen.remove(old) }; front = p; coming = nil; cover = nil
            Log.note("film: picture of \(name) at \(p.currentTime().seconds.short), asked \(s.short), opened after \(opened.short) s, shown after \(Date().timeIntervalSince(asked).short) s")
        } catch { if !Task.isCancelled { Log.note("film: could not open, \(error)"); again(s) } }
    }

    /// The same film from its lasting address, at the same second. Cures a film that stands still and an address that has lapsed.
    private func again(_ s: Double) {
        stalls += 1; fresh = Date(); if stalls > 4 { return close(.failed) }
        Log.note("film: opened again at \(s.short), try \(stalls)")
        Task { if stalls > 1 { try? await Task.sleep(for: .seconds(stalls)) }; if end == nil { go(film, s, fresh: true) } }
    }

    // MARK: four times a second

    private func look() {
        guard end == nil else { return }; let now = Date(), F = Self.films[film]
        if let p = front, coming == nil {
            time = p.currentTime().seconds
            if let e = p.currentItem?.error { Log.note("film: \(e)"); return again(time) }
            if playing, p.timeControlStatus == .paused, scrub == nil, now.timeIntervalSince(moved) > 1, time < F.s - 1 { playing = false; Task { await describe(time) } } // paused by the system
        }
        if playing, scrub == nil, time > F.s - 0.6 || front?.currentItem.map({ $0.duration.isNumeric && time > $0.duration.seconds - 0.15 }) == true, coming == nil { if let n = beside(1) { go(n, 0) } else { close(.finale) }; return }
        if let u = until, film > u.film || film == u.film && time >= u.s, coming == nil { return close(.time) }
        if spare == nil, coming == nil, F.s - time < 45, let n = beside(1) { let p = make(n); p.currentItem?.preferredForwardBufferDuration = 10; spare = (n, p) }
        if scrub == nil { Task { await describe(time) } }
        watch(now)
    }

    /// Now and then a film stands still and says nothing. So its clock is watched, and if no data comes either, it is opened again.
    /// While data comes the line is only slow, and opening again would throw away what is already here.
    private func watch(_ now: Date) {
        guard playing, scrub == nil, let p = coming ?? front else { moved = now; heard = now; if slow { slow = false }; return }
        let t = p.currentTime().seconds, b = p.currentItem?.loadedTimeRanges.map(\.timeRangeValue.end.seconds).max() ?? 0
        if t != spot { spot = t; moved = now; if now.timeIntervalSince(fresh) > 20 { stalls = 0 } }
        if b != loaded { loaded = b; heard = now }
        if slow != (now.timeIntervalSince(moved) > 2) { slow.toggle() }
        let quiet = now.timeIntervalSince(b - t > 30 ? moved : max(moved, heard)); if quiet > (ready ? 8 : 20) { Log.note("film: stood still at \(t.short) for \(quiet.short) s, buffered to \(b.short)"); moved = now; again(coming == nil ? t : time) }
    }

    // MARK: where this is in the story

    private func place(_ s: Double) async throws -> (Story.Unit, Double, Int) {
        let L = Self.films[film].units, j = L.lastIndex { $0.at <= s } ?? 0, q = L[j]
        guard let u = try await Story.shared().units.first(where: { $0.id == q.id }) else { throw CocoaError(.coderValueNotFound) }
        return (u, min(max(0, s - q.at), q.length - 0.05), j)
    }

    private func describe(_ s: Double, painted: Bool = false) async {
        guard let (u, t, j) = try? await place(s) else { return }
        guard let e = try? await Story.episode(u) else { title = u.title; verse = u.ref; return }
        let n = e.shot(t), k = e.shots[n].k, v = e.verses[e.verse(t)], q = Self.films[film].units[j]
        if title != u.title { title = u.title }; if verse != v.ref { verse = v.ref }
        let tag = !playing && scrub == nil && s >= q.at && s <= q.at + q.length && e.tags.indices.contains(k) ? e.tags[k] : nil; if tag != self.tag { self.tag = tag }
        if painted, let i = await Painting.image(u, k), scrub == nil || scrub == s { cover = i.asFilmed(k, (t - e.shots[n].from) / max(4, e.shots[n].to - e.shots[n].from)) }
        let key = "\(film) \(k) \(v.ref) \(playing)"; if key != shown, end == nil, scrub == nil { shown = key; words = v.words; post(); Log.note("film: \(s.short) \(u.id) \(v.ref) painting \(k)\(playing ? "" : " paused")\(UIApplication.shared.applicationState == .background ? " alone" : "")"); if await LockScreen.shared.paint(u, k) { post() } }
    }
    private func post() { LockScreen.shared.show(self, title: title, verse: "\(verse)  \(words)", at: time, of: Self.films[film].s, playing: playing, film: true) }
}

private extension UIImage {
    /// The part of a painting that the film shows at this point of its slow move, so that one passes into the other (as drawCover() in movie.js).
    func asFilmed(_ k: Int, _ q: Double) -> UIImage {
        guard let c = cgImage else { return self }; let w = Double(c.width), h = Double(c.height), z = 1 - 0.07 * min(max(q, 0), 1), iw = w * z, ih = iw * 9 / 16
        return c.cropping(to: CGRect(x: (w - iw) * (k % 2 == 1 ? 0.75 : 0.25), y: min(max(0, (h * z - ih) * 0.22 + h * (1 - z) * 0.35), h - ih), width: iw, height: ih)).map { UIImage(cgImage: $0) } ?? self
    }
}

/// The players' pictures, the newest at the bottom until the one above it is taken away.
final class Screen: UIView {
    private var layers: [(player: AVPlayer, layer: AVPlayerLayer)] = [], watching: [NSObjectProtocol] = []

    init() {
        super.init(frame: .zero); let n = NotificationCenter.default // with a picture attached, iOS stops a film when the phone is locked
        watching = [n.addObserver(forName: UIApplication.didEnterBackgroundNotification, object: nil, queue: .main) { [weak self] _ in MainActor.assumeIsolated { self?.layers.forEach { $0.layer.player = nil } } },
                    n.addObserver(forName: UIApplication.willEnterForegroundNotification, object: nil, queue: .main) { [weak self] _ in MainActor.assumeIsolated { self?.layers.forEach { $0.layer.player = $0.player } } }]
    }
    required init?(coder: NSCoder) { fatalError() }

    private var away: Bool { UIApplication.shared.applicationState == .background }
    func lay(_ p: AVPlayer) { guard !layers.contains(where: { $0.player === p }) else { return }; let l = AVPlayerLayer(player: away ? nil : p); l.frame = bounds; layer.insertSublayer(l, at: 0); layers.append((p, l)) }
    func remove(_ p: AVPlayer) { layers.filter { $0.player === p }.forEach { $0.layer.removeFromSuperlayer() }; layers.removeAll { $0.player === p } }
    func shows(_ p: AVPlayer) -> Bool { away || layers.contains { $0.player === p && $0.layer.isReadyForDisplay } }
    override func layoutSubviews() { CATransaction.begin(); CATransaction.setDisableActions(true); layers.forEach { $0.layer.frame = bounds }; CATransaction.commit() }
}
