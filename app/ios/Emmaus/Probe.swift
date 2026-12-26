import AVFoundation
import SwiftUI

/// Feasibility measurements. Results go to probe/server.py on the same Mac. Remove when the real app starts.
enum Probe {
    static let host = URL(string: "http://localhost:8805")!
    static var name: String? { UserDefaults.standard.string(forKey: "probe") }
    static var page: URL { UserDefaults.standard.string(forKey: "page").flatMap(URL.init) ?? host }

    static func log(_ event: String, _ more: [String: Any] = [:]) { Task { await send(event, more) } }

    static func send(_ event: String, _ more: [String: Any] = [:]) async {
        guard UserDefaults.standard.bool(forKey: "log") else { return }
        var r = URLRequest(url: host.appending(path: "log"))
        r.httpMethod = "POST"
        r.httpBody = try? JSONSerialization.data(withJSONObject: more.merging(["ev": event, "from": "native"]) { a, _ in a })
        _ = try? await URLSession.shared.data(for: r)
    }

    static func describe(_ e: Error) -> String {
        let n = e as NSError
        return "\(n.domain) \(n.code): \(n.localizedDescription) \(n.localizedFailureReason ?? "")" + ((n.userInfo[NSUnderlyingErrorKey] as? Error).map { " <- " + describe($0) } ?? "")
    }
}

struct FilmProbe: View {
    @State private var film = FilmPlayer()
    @State private var text = ""

    var body: some View {
        ZStack(alignment: .topLeading) {
            FilmView(player: film.player)
            Text(text).font(.system(size: 13, design: .monospaced)).foregroundStyle(.white).padding(.top, 70).padding(.horizontal, 12)
        }
        .task { await run() }
    }

    struct Film: Decodable { let id: String; let url: URL; let s: Double }

    func run() async {
        try? AVAudioSession.sharedInstance().setCategory(.playback)
        guard let d = try? await URLSession.shared.data(from: Probe.host.appending(path: "films.json")).0, let films = try? JSONDecoder().decode([Film].self, from: d) else { return Probe.log("native-done", ["error": "no films.json"]) }
        let some = films.filter { ["story-01-in-the-beginning", "story-31-the-cross-and-the-empty-tomb", "companion-11-letters"].contains($0.id) }
        for f in some { await measure("github, no hint: " + f.id, f.url, nil) }
        for f in some { await measure("github, MIME hint: " + f.id, f.url, "video/mp4") }
        for p in ["mp4/film.mp4", "octet/film.mp4", "octet/film", "redirect/film.mp4", "redirect/film"] {
            await measure("local " + p, Probe.host.appending(path: "media/" + p), nil)
        }
        await measure("local octet/film, MIME hint", Probe.host.appending(path: "media/octet/film"), "video/mp4")
        await measure("local redirect/film, MIME hint", Probe.host.appending(path: "media/redirect/film"), "video/mp4")
        await expiry()
        for f in films { await measure("all: " + f.id, f.url, "video/mp4", seek: min(900, f.s - 60), run: 1) }
        Probe.log("native-done")
    }

    func measure(_ what: String, _ url: URL, _ mime: String?, seek: Double = 900, run: Double = 4) async {
        var r: [String: Any] = ["what": what]
        let t0 = Date(); func ms(_ d: Date) -> Int { Int(Date().timeIntervalSince(d) * 1000) }
        do {
            let a = FilmPlayer.asset(url, mime: mime)
            try await film.open(a)
            r["ready_ms"] = ms(t0); r["duration"] = film.player.currentItem?.duration.seconds; r["size"] = "\(film.player.currentItem?.presentationSize ?? .zero)"
            let t1 = Date(); await film.seek(seek); r["seek_ms"] = ms(t1); r["at"] = film.player.currentTime().seconds
            let t2 = Date(); film.player.play()
            while film.player.currentTime().seconds < seek + run, Date().timeIntervalSince(t2) < 30 { try await Task.sleep(for: .milliseconds(50)) }
            r["played_s"] = film.player.currentTime().seconds - seek; r["play_ms"] = ms(t2); r["ok"] = film.player.currentTime().seconds >= seek + run
            r["picture"] = await brightness()
            if run > 3 { text = what; await Probe.send("shot", ["name": "native-" + what]) }
        } catch { r["ok"] = false; r["error"] = Probe.describe(error); r["ready_ms"] = ms(t0) }
        film.player.pause()
        text = "\(what)\nready \(r["ready_ms"] ?? "-") ms, seek \(r["seek_ms"] ?? "-") ms\n\(r["error"] ?? "playing from \(seek) s")"
        Probe.log("film", r)
    }

    /// Mean brightness (0 to 255) of the film's own picture at this moment: proof that it was decoded, not only that time went by.
    func brightness() async -> Int {
        let out = AVPlayerItemVideoOutput(pixelBufferAttributes: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA])
        film.player.currentItem?.add(out)
        for _ in 0..<40 {
            try? await Task.sleep(for: .milliseconds(50))
            guard let b = out.copyPixelBuffer(forItemTime: film.player.currentTime(), itemTimeForDisplay: nil) else { continue }
            CVPixelBufferLockBaseAddress(b, .readOnly); defer { CVPixelBufferUnlockBaseAddress(b, .readOnly) }
            let p = CVPixelBufferGetBaseAddress(b)!.assumingMemoryBound(to: UInt8.self), row = CVPixelBufferGetBytesPerRow(b), w = CVPixelBufferGetWidth(b), h = CVPixelBufferGetHeight(b)
            var sum = 0, n = 0
            for y in stride(from: 0, to: h, by: 20) { for x in stride(from: 0, to: w, by: 20) { let q = p + y * row + x * 4; sum += (Int(q[0]) + Int(q[1]) + Int(q[2])) / 3; n += 1 } }
            return sum / n
        }
        return -1
    }

    /// GitHub's real address is a signed link that lapses after about an hour. This one lapses after 20 seconds.
    func expiry() async {
        var r: [String: Any] = ["what": "link lapses while paused"]
        do {
            try await film.open(FilmPlayer.asset(Probe.host.appending(path: "media/lapsing/film.mp4")))
            film.player.play(); try await Task.sleep(for: .seconds(3)); film.player.pause()
            try await Task.sleep(for: .seconds(25))
            let t = Date(); await film.seek(900); film.player.play()
            while film.player.currentTime().seconds < 904, Date().timeIntervalSince(t) < 25 { try await Task.sleep(for: .milliseconds(50)) }
            r["ok"] = film.player.currentTime().seconds >= 904; r["at"] = film.player.currentTime().seconds; r["ms"] = Int(Date().timeIntervalSince(t) * 1000)
            if let e = film.player.currentItem?.error { r["error"] = Probe.describe(e) }
        } catch { r["ok"] = false; r["error"] = Probe.describe(error) }
        film.player.pause(); Probe.log("film", r)
    }
}

struct NarrationProbe: View {
    @State private var voice = Narrator()
    /// playback: as the real app. ambient: a category that a phone silences when locked. none: no sound, so iOS may put the app to sleep.
    let kind = UserDefaults.standard.string(forKey: "voice") ?? "playback"

    var body: some View {
        Text("Narration probe").foregroundStyle(.white).frame(maxWidth: .infinity, maxHeight: .infinity).task {
            var q = URLRequest(url: Probe.host.appending(path: "a/36.webp")); q.setValue("bytes=100-249456", forHTTPHeaderField: "Range")
            if kind != "none" { do { try voice.play(try await URLSession.shared.data(for: q).0, title: "Revelation 15", category: kind == "ambient" ? .ambient : .playback) } catch { return Probe.log("narration", ["error": Probe.describe(error)]) } }
            while true {
                Probe.log("narration", ["voice": kind, "t": voice.player?.currentTime ?? -1, "playing": voice.player?.isPlaying ?? false, "state": ["active", "inactive", "background"][UIApplication.shared.applicationState.rawValue], "unlocked": UIApplication.shared.isProtectedDataAvailable])
                try? await Task.sleep(for: .seconds(1))
            }
        }
    }
}
