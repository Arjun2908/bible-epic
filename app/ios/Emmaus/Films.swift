import Network
import SwiftUI

/// Films kept on the phone, as light copies (720p). They are fetched by the system, so it goes on when the app is closed, and are given to the page from inside the app.
@MainActor final class Films: NSObject, ObservableObject, URLSessionDownloadDelegate {
    struct Film: Decodable { let id: String, url: String, light: Int? }
    enum State: Equatable { case away, busy(Double), kept }
    let all: [Film] = Place.json("films.json", [Film].self) ?? []       // in the order of the parts
    @Published private(set) var states: [Int: State] = [:]
    var changed: () -> Void = { }, finished: (() -> Void)?              // the system woke the app to tell it that everything is here
    private let folder = URL.applicationSupportDirectory.appending(path: "films"), server = FilmServer()
    private var session: URLSession!

    override init() {
        super.init(); var f = folder, out = URLResourceValues(); out.isExcludedFromBackup = true; try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true); try? f.setResourceValues(out)
        for i in all.indices where FileManager.default.fileExists(atPath: file(i).path) { states[i] = .kept }
        let c = URLSessionConfiguration.background(withIdentifier: "app.emmaus.films"); c.sessionSendsLaunchEvents = true; c.isDiscretionary = false
        session = URLSession(configuration: c, delegate: self, delegateQueue: .main)
        session.getAllTasks { L in let n = L.filter { $0.state == .running }.compactMap { $0.taskDescription }; Task { @MainActor in for x in n { if let i = self.number(x), self.states[i] == nil { self.states[i] = .busy(0) } } } }
    }

    func state(_ i: Int) -> State { states[i] ?? .away }
    func size(_ i: Int) -> Int? { all.indices.contains(i) ? all[i].light : nil }
    private func file(_ i: Int) -> URL { folder.appending(path: all[i].id + ".mp4") }
    private func number(_ id: String?) -> Int? { all.firstIndex { $0.id == id } }

    func keep(_ i: Int) {
        guard state(i) == .away, size(i) != nil, let u = URL(string: all[i].url.replacingOccurrences(of: ".mp4", with: "-light.mp4")) else { return }
        let t = session.downloadTask(with: u); t.taskDescription = all[i].id; t.resume(); states[i] = .busy(0); Log.note("films: \(all[i].id) started")
    }
    func remove(_ i: Int) {
        let id = all[i].id; session.getAllTasks { L in for t in L where t.taskDescription == id { t.cancel() } }
        try? FileManager.default.removeItem(at: file(i)); states[i] = nil; Log.note("films: \(all[i].id) removed"); changed()
    }

    /// Where the page finds the films that are here. A sleeping app loses its server, so it is opened again after every sleep.
    func open(again: Bool = false) async -> [String: String] {
        let here = all.indices.filter { state($0) == .kept }; guard !here.isEmpty else { return [:] }
        guard let base = await server.open(folder, again: again) else { Log.note("films: no server"); return [:] }
        return Dictionary(uniqueKeysWithValues: here.map { (all[$0].id, base + all[$0].id + ".mp4") })
    }

    nonisolated func urlSession(_ s: URLSession, downloadTask t: URLSessionDownloadTask, didFinishDownloadingTo f: URL) {
        MainActor.assumeIsolated {
            guard let i = number(t.taskDescription) else { return }; let n = (try? FileManager.default.attributesOfItem(atPath: f.path)[.size] as? Int) ?? 0
            guard (t.response as? HTTPURLResponse)?.statusCode == 200, n == size(i) ?? n, n > 1_000_000 else { Log.note("films: \(all[i].id) came broken, \(n) bytes"); states[i] = nil; return }
            try? FileManager.default.removeItem(at: file(i)); do { try FileManager.default.moveItem(at: f, to: file(i)); states[i] = .kept; Log.note("films: \(all[i].id) is on the phone, \(n) bytes"); changed() } catch { states[i] = nil; Log.note("films: could not keep it, \(error)") }
        }
    }
    nonisolated func urlSession(_ s: URLSession, downloadTask t: URLSessionDownloadTask, didWriteData _: Int64, totalBytesWritten n: Int64, totalBytesExpectedToWrite all_: Int64) {
        MainActor.assumeIsolated { if let i = number(t.taskDescription) { let p = Double(n) / Double(max(1, all_ > 0 ? all_ : Int64(size(i) ?? 1))); if case let .busy(q) = state(i), p - q < 0.005, p < 1 { return }; states[i] = .busy(p) } }
    }
    nonisolated func urlSession(_ s: URLSession, task t: URLSessionTask, didCompleteWithError e: (any Error)?) {
        guard let e else { return }; MainActor.assumeIsolated { if let i = number(t.taskDescription), state(i) != .kept { states[i] = nil; Log.note("films: \(all[i].id) stopped, \(e.localizedDescription)") } }
    }
    nonisolated func urlSessionDidFinishEvents(forBackgroundURLSession s: URLSession) { MainActor.assumeIsolated { finished?(); finished = nil } }
}

/// A web server for one folder, that only this phone can reach and only with a secret in the address: the page's film player asks for films by http and in no other way.
final class FilmServer: @unchecked Sendable {
    private let line = DispatchQueue(label: "films"), secret = UUID().uuidString
    private var listener: NWListener?, folder = URL.temporaryDirectory, base: String?

    func open(_ f: URL, again: Bool) async -> String? {
        await withCheckedContinuation { (c: CheckedContinuation<String?, Never>) in
            line.async { [self] in
                if !again, let base { return c.resume(returning: base) }
                listener?.stateUpdateHandler = nil; listener?.cancel(); base = nil; folder = f; let p = NWParameters.tcp; p.requiredInterfaceType = .loopback; p.allowLocalEndpointReuse = true
                guard let l = try? NWListener(using: p) else { return c.resume(returning: nil) }; listener = l; var told = false
                l.newConnectionHandler = { [self] n in n.start(queue: line); hear(n, Data()) }
                l.stateUpdateHandler = { [self] s in
                    switch s {
                    case .ready: if !told, let q = l.port { told = true; base = "http://localhost:\(q.rawValue)/\(secret)/"; c.resume(returning: base) }
                    case .failed, .cancelled: if !told { told = true; c.resume(returning: nil) } else { base = nil }
                    default: break
                    }
                }
                l.start(queue: line)
            }
        }
    }

    private func hear(_ n: NWConnection, _ had: Data) { // one question after the other on the same line
        n.receive(minimumIncompleteLength: 1, maximumLength: 16_384) { [self] d, _, over, e in
            let all = had + (d ?? Data()); guard e == nil, all.count < 32_768 else { return n.cancel() }
            if let end = all.range(of: Data("\r\n\r\n".utf8)) { answer(n, String(decoding: all[all.startIndex..<end.lowerBound], as: UTF8.self)) } else if over { n.cancel() } else { hear(n, all) }
        }
    }

    private func answer(_ n: NWConnection, _ q: String) {
        let L = q.components(separatedBy: "\r\n"), first = L[0].split(separator: " "); guard first.count >= 2 else { return n.cancel() }
        let path = first[1].split(separator: "/").map(String.init), head = first[0] == "HEAD"
        guard path.count == 2, path[0] == secret, !path[1].contains(".."), let h = try? FileHandle(forReadingFrom: folder.appending(path: path[1])), let size = try? Int(h.seekToEnd()) else { return tell(n, "404 Not Found", ["Content-Length: 0"]) { [self] in hear(n, Data()) } }
        var r = 0..<size, code = "200 OK", more = ["Content-Type: video/mp4", "Accept-Ranges: bytes"]
        if let x = L.first(where: { $0.lowercased().hasPrefix("range: bytes=") }) {
            let p = x.split(separator: "=")[1].split(separator: "-", omittingEmptySubsequences: false).map { Int($0) }
            if p.count == 2 { let a = p[0] ?? max(0, size - (p[1] ?? 0)), b = p[0] == nil ? size : min(size, (p[1] ?? size - 1) + 1); guard a < b else { return tell(n, "416 Range Not Satisfiable", ["Content-Range: bytes */\(size)", "Content-Length: 0"]) { [self] in hear(n, Data()) } }; r = a..<b; code = "206 Partial Content"; more.append("Content-Range: bytes \(a)-\(b - 1)/\(size)") }
        }
        more.append("Content-Length: \(r.count)"); tell(n, code, more) { [self] in if head { hear(n, Data()) } else { give(n, h, r) } }
    }
    private func tell(_ n: NWConnection, _ code: String, _ more: [String], _ then: @escaping () -> Void) {
        n.send(content: Data((["HTTP/1.1 " + code] + more + ["Connection: keep-alive", "", ""]).joined(separator: "\r\n").utf8), completion: .contentProcessed { e in if e == nil { then() } else { n.cancel() } })
    }
    private func give(_ n: NWConnection, _ h: FileHandle, _ r: Range<Int>) { // piece by piece, as fast as the player takes it
        guard !r.isEmpty else { try? h.close(); return hear(n, Data()) }
        guard (try? h.seek(toOffset: UInt64(r.lowerBound))) != nil, let d = try? h.read(upToCount: min(r.count, 1 << 19)), !d.isEmpty else { return n.cancel() }
        n.send(content: d, completion: .contentProcessed { [self] e in if e == nil { give(n, h, r.lowerBound + d.count..<r.upperBound) } else { try? h.close(); n.cancel() } })
    }
}
