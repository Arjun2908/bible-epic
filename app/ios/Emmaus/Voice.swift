import AVFoundation
import UIKit

/// The narration while the page sleeps, as on a locked phone. It finds its own way: on to the next episode, and to the end of a set time.
@MainActor final class Voice: Sounding {
    enum State: String { case off, wait, on }
    private(set) var state = State.off, i: Int? // the episode
    var until: (i: Int, t: Double)?    // "Set a time"
    var going: Bool { state != .off }

    private let engine = AVAudioEngine(), node = AVAudioPlayerNode(), format = AVAudioFormat(standardFormatWithSampleRate: 24_000, channels: 1)!
    private var unit: Story.Unit?, episode: Episode?, shown = "", queue: [(at: Double, from: Double, to: Double)] = [] // seconds of the player, seconds of the episode
    private var heldAt = 0.0
    private var held = 0.0 { didSet { heldAt = ProcessInfo.processInfo.systemUptime } } // the last second that is known, and when that was
    private var work: Task<Void, Never>?, beat: Task<Void, Never>?, watching: NSObjectProtocol?
    private static let loud = Place.json("loudness.json", [String: Double].self) ?? [:]

    init() {
        engine.attach(node); engine.connect(node, to: engine.mainMixerNode, format: format)
        watching = NotificationCenter.default.addObserver(forName: .AVAudioEngineConfigurationChange, object: engine, queue: .main) { [weak self] _ in // other headphones: the engine has stopped
            MainActor.assumeIsolated { if let self, self.state == .on, let i = self.i { let t = self.held + min(0.5, ProcessInfo.processInfo.systemUptime - self.heldAt); Log.note("voice: the way out has changed at \(t.short)"); self.speak(i, at: t) } }
        }
    }

    /// The second of the episode that is being heard.
    var now: Double {
        guard state == .on, let r = node.lastRenderTime, let p = node.playerTime(forNodeTime: r) else { return held }
        let x = Double(p.sampleTime) / p.sampleRate; guard let q = queue.last(where: { $0.at <= x }) ?? queue.first else { return held }
        return min(q.to, q.from + max(0, x - q.at))
    }

    func speak(_ i: Int, at t: Double) {
        work?.cancel(); node.stop(); queue = []; self.i = i; unit = nil; episode = nil; held = t; state = .wait
        do { try LockScreen.shared.take(self) } catch { Log.note("voice: no sound yet, \(error)") } // at once: a sleeping app may not ask later
        let night = UIApplication.shared.beginBackgroundTask(); Task { try? await Task.sleep(for: .seconds(20)); UIApplication.shared.endBackgroundTask(night) } // until there is sound, nothing else keeps the app awake
        work = Task { do { try await run(i, t) } catch { if !Task.isCancelled { Log.note("voice: stopped, \(error)"); state = .off; LockScreen.shared.stopped(self) } } }
        if beat == nil { beat = Task { while !Task.isCancelled { try? await Task.sleep(for: .milliseconds(250)); look() } } }
    }

    /// The page is awake again and speaks for itself.
    func leave() { held = now; work?.cancel(); state = .off; node.stop(); engine.stop(); beat?.cancel(); beat = nil; i = nil; until = nil; LockScreen.shared.leave(self) }
    /// The film has taken over: a short fade, so that nothing clicks.
    func fade() async { for k in 1...6 { node.volume = 1 - Float(k) / 6; try? await Task.sleep(for: .milliseconds(20)) }; leave(); node.volume = 1 }
    /// The page has let go of its player: now this is the one that the lock screen belongs to.
    func shout() { guard state != .off else { return }; do { try LockScreen.shared.claim(self) } catch { Log.note("voice: no claim, \(error)") }; shown = "" }
    func play() { if state == .off, let i { speak(i, at: held) } }
    func pause() { guard state != .off else { return }; held = now; work?.cancel(); state = .off; node.stop(); engine.stop(); beat?.cancel(); beat = nil; show() }
    func skip(_ way: Int) {
        guard let was = i else { return }
        if way < 0, now > 5 { speak(was, at: 0); return }
        Task { guard let story = try? await Story.shared(), i == was else { return }
            var i = was + way; while story.units.indices.contains(i), !good(story.units[i]) { i += way }
            if story.units.indices.contains(i) { speak(i, at: 0) } else { pause() } }
    }
    private func good(_ u: Story.Unit) -> Bool { !u.blank }

    // MARK: pieces of about a minute, joined without a gap

    private func run(_ i: Int, _ t: Double) async throws {
        let u = try await Story.shared().units[i], e = try await Story.episode(u); try Task.checkCancellation()
        unit = u; episode = e; shown = ""; guard !e.pieces.isEmpty else { throw Packs.Missing(path: "voice of \(u.id)", code: 0) }
        var n = e.pieces.lastIndex { $0.from <= t } ?? 0, from = t, when = 0.0
        while n < e.pieces.count {
            let p = e.pieces[n], to = n + 1 < e.pieces.count ? e.pieces[n + 1].from : u.seconds; n += 1; guard to > from else { continue }
            let b = try await sound(u, p, from - p.from ..< to - p.from); try Task.checkCancellation()
            if queue.isEmpty { try LockScreen.shared.take(self); if !engine.isRunning { engine.prepare(); try engine.start() } }
            else if let r = node.lastRenderTime, let x = node.playerTime(forNodeTime: r) { when = max(when, Double(x.sampleTime) / x.sampleRate + 0.05) } // only if the network was too slow
            add(b, when, from, to); when += to - from; from = to
            if queue.count == 1 { node.play(); state = .on; Log.note("voice: \(u.id) from \(t.short)"); look() }
            while queue.last!.to - now > 12 { try await Task.sleep(for: .milliseconds(400)) }
        }
    }

    private func add(_ b: AVAudioPCMBuffer, _ when: Double, _ from: Double, _ to: Double) {
        node.scheduleBuffer(b, at: AVAudioTime(sampleTime: AVAudioFramePosition(when * format.sampleRate), atRate: format.sampleRate), options: [], completionHandler: nil); queue.append((when, from, to))
    }

    private func sound(_ u: Story.Unit, _ p: Episode.Piece, _ r: Range<Double>) async throws -> AVAudioPCMBuffer { Self.cut(try await whole(u, p), r) }

    /// The last few minutes that were decoded are kept, so that it can go on at once from any second of them.
    private var ready: [(key: String, sound: AVAudioPCMBuffer)] = [], making: String?
    private func whole(_ u: Story.Unit, _ p: Episode.Piece) async throws -> AVAudioPCMBuffer {
        let key = "\(u.i) \(p.from)"; if let k = ready.firstIndex(where: { $0.key == key }) { let x = ready.remove(at: k); ready.append(x); return x.sound }
        let d = try await Packs.shared.read("a/\(u.part).webp", p.bytes).data, gain = Float(pow(10, (Self.loud[u.id] ?? 0) / 20))
        let b = try await Task.detached { try Self.decode(d, p, gain) }.value; ready.removeAll { $0.key == key }; ready.append((key, b)); if ready.count > 3 { ready.removeFirst() }; return b
    }
    /// While a film plays, the minute it is in is made ready: the phone may be locked at any moment.
    func warm(_ i: Int, _ t: Double) {
        guard state == .off else { return }
        Task { guard let u = try? await Story.shared().units[i], let e = try? await Story.episode(u), let p = e.pieces.last(where: { $0.from <= t + 8 }) else { return } // the next one a little before it begins
            let key = "\(u.i) \(p.from)"; guard making != key, !ready.contains(where: { $0.key == key }) else { return }; making = key; _ = try? await whole(u, p); making = nil }
    }

    private nonisolated static func cut(_ all: AVAudioPCMBuffer, _ r: Range<Double>) -> AVAudioPCMBuffer {
        let rate = all.format.sampleRate, n = Int(all.frameLength), a = min(Int(r.lowerBound * rate), n - 1), c = max(1, min(Int((r.upperBound - r.lowerBound) * rate), n - a))
        let out = AVAudioPCMBuffer(pcmFormat: all.format, frameCapacity: AVAudioFrameCount(c))!; out.floatChannelData![0].update(from: all.floatChannelData![0] + a, count: c); out.frameLength = AVAudioFrameCount(c); return out
    }

    /// An mp3 has silence in front that some decoders remove and some do not. The true length tells what this one did (as lead() in voice.js).
    private nonisolated static func decode(_ d: Data, _ p: Episode.Piece, _ gain: Float) throws -> AVAudioPCMBuffer {
        let f = URL.temporaryDirectory.appending(path: UUID().uuidString + ".mp3"); try d.write(to: f); defer { try? FileManager.default.removeItem(at: f) }
        let a = try AVAudioFile(forReading: f)
        guard let all = AVAudioPCMBuffer(pcmFormat: a.processingFormat, frameCapacity: AVAudioFrameCount(a.length)) else { throw CocoaError(.fileReadCorruptFile) }
        try a.read(into: all)
        let over = Int(all.frameLength) - p.samples, lead = p.samples == 0 || over < 850 ? 0 : over < p.extra + 288 ? 1105 : 1681, count = Int(all.frameLength) - lead
        guard count > 0, let out = AVAudioPCMBuffer(pcmFormat: a.processingFormat, frameCapacity: AVAudioFrameCount(count)), let x = all.floatChannelData?[0], let y = out.floatChannelData?[0] else { throw CocoaError(.fileReadCorruptFile) }
        var sum: Float = 0
        for i in 0..<count { let v = x[lead + i] * gain, m = abs(v); sum += v * v; y[i] = m < 0.7 ? v : (0.7 + 0.29 * tanh((m - 0.7) / 0.29)) * (v < 0 ? -1 : 1) } // the few loud peaks are rounded, not cut
        out.frameLength = AVAudioFrameCount(count); Log.note("voice: piece decoded \(all.frameLength), true \(p.samples), skipped \(lead), loudness \((20 * log10(sum / Float(count)) / 2).rounded()) dB"); return out
    }

    // MARK: four times a second

    private var alone: Bool { UIApplication.shared.applicationState == .background }

    private func look() {
        guard state != .off, let u = unit, episode != nil else { return }
        let t = now; held = t
        if let end = until, u.i > end.i || u.i == end.i && t >= end.t { until = nil; Log.note("voice: the set time is over"); return pause() }
        if state == .on, t >= u.seconds - 0.05 { return skip(1) }
        show()
    }

    private func show() {
        guard let u = unit, let e = episode else { return }
        let t = held, k = e.shots[e.shot(t)].k, v = e.verses[e.verse(t)], key = "\(u.i) \(k) \(v.ref) \(state)"; guard key != shown else { return }; shown = key
        let post = { [weak self] in guard let self else { return }; LockScreen.shared.show(self, title: u.title, verse: "\(v.ref)  \(v.words)", at: self.held, of: u.seconds, playing: self.state != .off) }
        post(); Log.note("voice: \(u.id) \(t.short) \(v.ref) painting \(k) \(state.rawValue)\(alone ? " alone" : "")")
        Task { if await LockScreen.shared.paint(u, k), shown == key { post() } }
    }
}
