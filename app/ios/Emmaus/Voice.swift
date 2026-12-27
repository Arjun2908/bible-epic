import AVFoundation
import UIKit

/// The narration. While the page is awake it leads: it says where to speak and asks for the time. On a locked phone the page sleeps, and
/// the voice finds its own way: on to the next episode, past what a chosen person does not take part in, and to the end of a set time.
@MainActor final class Voice: Sounding {
    enum State: String { case off, wait, on }
    private(set) var state = State.off, i: Int? // the episode
    var turn = 0                       // the page's last order; what is told to the page carries it, so that late news can be ignored
    var until: (i: Int, t: Double)?    // "Set a time"
    var only: Set<Int>?                // walking with one person: the paintings with that person
    var tell: () -> Void = {}

    private let engine = AVAudioEngine(), node = AVAudioPlayerNode(), format = AVAudioFormat(standardFormatWithSampleRate: 24_000, channels: 1)!
    private var unit: Story.Unit?, episode: Episode?, held = 0.0, shown = "", ended: Date?, queue: [(at: Double, from: Double, to: Double)] = [] // seconds of the player, seconds of the episode
    private var work: Task<Void, Never>?, beat: Task<Void, Never>?, watching: NSObjectProtocol?
    private static let loud = Place.json("loudness.json", [String: Double].self) ?? [:]

    init() {
        engine.attach(node); engine.connect(node, to: engine.mainMixerNode, format: format)
        watching = NotificationCenter.default.addObserver(forName: .AVAudioEngineConfigurationChange, object: engine, queue: .main) { [weak self] _ in // other headphones: the engine has stopped
            MainActor.assumeIsolated { if let self, self.state == .on, let i = self.i { Log.note("voice: the way out has changed"); self.speak(i, at: self.held) } }
        }
    }

    /// The second of the episode that is being heard.
    var now: Double {
        guard state == .on, let r = node.lastRenderTime, let p = node.playerTime(forNodeTime: r) else { return held }
        let x = Double(p.sampleTime) / p.sampleRate; guard let q = queue.last(where: { $0.at <= x }) ?? queue.first else { return held }
        return min(q.to, q.from + max(0, x - q.at))
    }

    func speak(_ i: Int, at t: Double) {
        work?.cancel(); node.stop(); queue = []; self.i = i; unit = nil; episode = nil; held = t; ended = nil; state = .wait
        work = Task { do { try await run(i, t) } catch { if !Task.isCancelled { Log.note("voice: stopped, \(error)"); state = .off; LockScreen.shared.stopped(self); tell() } } }
        if beat == nil { beat = Task { while !Task.isCancelled { try? await Task.sleep(for: .milliseconds(250)); look() } } }
    }

    func play() { if state == .off, let i { speak(i, at: held); tell() } }
    func pause() { guard state != .off else { return }; held = now; work?.cancel(); state = .off; node.stop(); beat?.cancel(); beat = nil; show(); tell() }
    func skip(_ way: Int) {
        guard let was = i else { return }
        if way < 0, now > 5 { speak(was, at: 0); return tell() }
        Task { guard let story = try? await Story.shared(), i == was else { return }
            var i = was + way; while story.units.indices.contains(i), !good(story.units[i]) { i += way }
            if story.units.indices.contains(i) { speak(i, at: 0); tell() } else { pause() } }
    }
    private func good(_ u: Story.Unit) -> Bool { !u.blank && only.map { o in (u.first..<u.first + u.count).contains { o.contains($0) } } ?? true }

    // MARK: pieces of about a minute, joined without a gap

    private func run(_ i: Int, _ t: Double) async throws {
        let u = try await Story.shared().units[i], e = try await Story.episode(u); try Task.checkCancellation()
        unit = u; episode = e; shown = ""; guard !e.pieces.isEmpty else { throw Packs.Missing(path: "voice of \(u.id)", code: 0) }
        var n = e.pieces.lastIndex { $0.from <= t } ?? 0, from = t, when = 0.0
        while n < e.pieces.count {
            let p = e.pieces[n], to = n + 1 < e.pieces.count ? e.pieces[n + 1].from : u.seconds; n += 1; guard to > from else { continue }
            let b = try await sound(u, p, from - p.from ..< to - p.from); try Task.checkCancellation()
            if queue.isEmpty { try LockScreen.shared.take(self, film: false); if !engine.isRunning { engine.prepare(); try engine.start() } }
            else if let r = node.lastRenderTime, let x = node.playerTime(forNodeTime: r) { when = max(when, Double(x.sampleTime) / x.sampleRate + 0.05) } // only if the network was too slow
            add(b, when, from, to); when += to - from; from = to
            if queue.count == 1 { node.play(); state = .on; Log.note("voice: \(u.id) from \(t.short)"); look(); tell() }
            while queue.last!.to - now > 12 { try await Task.sleep(for: .milliseconds(400)) }
        }
    }

    private func add(_ b: AVAudioPCMBuffer, _ when: Double, _ from: Double, _ to: Double) {
        node.scheduleBuffer(b, at: AVAudioTime(sampleTime: AVAudioFramePosition(when * format.sampleRate), atRate: format.sampleRate), options: [], completionHandler: nil); queue.append((when, from, to))
    }

    private func sound(_ u: Story.Unit, _ p: Episode.Piece, _ r: Range<Double>) async throws -> AVAudioPCMBuffer {
        let d = try await Packs.shared.read("a/\(u.part).webp", p.bytes).data, gain = Float(pow(10, (Self.loud[u.id] ?? 0) / 20))
        return try await Task.detached { try Self.decode(d, p, r, gain) }.value
    }

    /// An mp3 has silence in front that some decoders remove and some do not. The true length tells what this one did (as lead() in voice.js).
    private nonisolated static func decode(_ d: Data, _ p: Episode.Piece, _ r: Range<Double>, _ gain: Float) throws -> AVAudioPCMBuffer {
        let f = URL.temporaryDirectory.appending(path: UUID().uuidString + ".mp3"); try d.write(to: f); defer { try? FileManager.default.removeItem(at: f) }
        let a = try AVAudioFile(forReading: f), rate = a.processingFormat.sampleRate
        guard let all = AVAudioPCMBuffer(pcmFormat: a.processingFormat, frameCapacity: AVAudioFrameCount(a.length)) else { throw CocoaError(.fileReadCorruptFile) }
        try a.read(into: all)
        let over = Int(all.frameLength) - p.samples, lead = p.samples == 0 || over < 850 ? 0 : over < p.extra + 288 ? 1105 : 1681
        let first = min(lead + Int(r.lowerBound * rate), Int(all.frameLength)), count = min(Int((r.upperBound - r.lowerBound) * rate), Int(all.frameLength) - first)
        guard count > 0, let out = AVAudioPCMBuffer(pcmFormat: a.processingFormat, frameCapacity: AVAudioFrameCount(count)), let x = all.floatChannelData?[0], let y = out.floatChannelData?[0] else { throw CocoaError(.fileReadCorruptFile) }
        var sum: Float = 0
        for i in 0..<count { let v = x[first + i] * gain, m = abs(v); sum += v * v; y[i] = m < 0.7 ? v : (0.7 + 0.29 * tanh((m - 0.7) / 0.29)) * (v < 0 ? -1 : 1) } // the few loud peaks are rounded, not cut
        out.frameLength = AVAudioFrameCount(count); Log.note("voice: piece decoded \(all.frameLength), true \(p.samples), skipped \(lead), loudness \((20 * log10(sum / Float(count)) / 2).rounded()) dB"); return out
    }

    // MARK: four times a second

    private var alone: Bool { UIApplication.shared.applicationState == .background }
    private var beats = 0

    private func look() {
        guard state != .off, let u = unit, let e = episode else { return }
        let t = now; held = t; beats += 1
        if alone {
            if let end = until, u.i > end.i || u.i == end.i && t >= end.t { until = nil; Log.note("voice: the set time is over"); return pause() }
            if let o = only, t > e.verses[e.verse(t)].to + 0.2 { // the same rule as follow() in walk.js
                let v = e.verse(t), has = { (b: Episode.Verse) in e.shots.contains { $0.to > b.from + 0.3 && $0.from < b.to - 0.3 && o.contains(u.first + $0.k) } }
                if v + 1 < e.verses.count, !has(e.verses[v + 1]) { if let w = e.verses[(v + 1)...].first(where: has) { return speak(u.i, at: w.from - 0.15) } else { return skip(1) } }
            }
        }
        if state == .on, t >= u.seconds - 0.05 { // the page says what comes next. If it does not, go on without it
            ended = ended ?? Date(); if alone || Date().timeIntervalSince(ended!) > 1.5 { return skip(1) }
        }
        show(); if beats % 4 == 0, !alone { tell() }
    }

    private func show() {
        guard let u = unit, let e = episode else { return }
        let t = held, k = e.shots[e.shot(t)].k, v = e.verses[e.verse(t)], key = "\(u.i) \(k) \(v.ref) \(state)"; guard key != shown else { return }; shown = key
        let post = { [weak self] in guard let self else { return }; LockScreen.shared.show(self, title: u.title, verse: "\(v.ref)  \(v.words)", at: self.held, of: u.seconds, playing: self.state != .off) }
        post(); Log.note("voice: \(u.id) \(t.short) \(v.ref) painting \(k) \(state.rawValue)\(alone ? " alone" : "")")
        Task { if await LockScreen.shared.paint(u, k), shown == key { post() } }
    }
}
