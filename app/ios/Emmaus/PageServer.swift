import WebKit

/// Serves the page and its data from inside the app, at emmaus://app/. Page files come from the app, everything else from the packs.
/// Byte ranges are answered as a web server would, for the page's own reading and for the sound and pictures.
@MainActor final class PageServer: NSObject, WKURLSchemeHandler {
    static let home = URL(string: "emmaus://app/index.html")!
    private var live: [ObjectIdentifier: Task<Void, Never>] = [:]

    func webView(_ v: WKWebView, start task: any WKURLSchemeTask) {
        let id = ObjectIdentifier(task), q = task.request
        live[id] = Task {
            do {
                let (d, r) = try await Self.answer(q); guard live.removeValue(forKey: id) != nil else { return }
                task.didReceive(r); task.didReceive(d); task.didFinish()
            } catch {
                guard live.removeValue(forKey: id) != nil else { return } // WebKit does not want to hear from a request that it has given up
                if let m = error as? Packs.Missing { Log.note("page: \(m.path) is not there (\(m.code))"); task.didReceive(Self.head(q, m.code == 0 ? 502 : m.code, 0)); task.didFinish() } else { task.didFailWithError(error) }
            }
        }
    }
    func webView(_ v: WKWebView, stop task: any WKURLSchemeTask) { live.removeValue(forKey: ObjectIdentifier(task))?.cancel() }

    private static func answer(_ q: URLRequest) async throws -> (Data, HTTPURLResponse) {
        let path = String((q.url?.path() ?? "/").dropFirst()), asked = q.value(forHTTPHeaderField: "Range").flatMap(range)
        let mine = path.hasPrefix("page/") ? Bundle.main.resourceURL!.appending(path: path) : Place.page.appending(path: path)
        if !path.contains(".."), FileManager.default.fileExists(atPath: mine.path()) {
            var d = path == "index.html" ? try index(mine) : try Data(contentsOf: mine)
            if path == "films.json", Place.noFilms { d = Data(String(decoding: d, as: UTF8.self).replacingOccurrences(of: "https://github.com", with: "emmaus://app/none").utf8) }
            guard let r = asked?.clamped(to: 0..<d.count) else { return (d, head(q, 200, d.count)) }
            return (d.subdata(in: r), head(q, 206, r.count, r, of: d.count))
        }
        let (d, total) = try await Packs.shared.read(path, asked)
        return (d, asked == nil ? head(q, 200, d.count) : head(q, 206, d.count, asked!.lowerBound..<asked!.lowerBound + d.count, of: total))
    }

    /// The page as on the website, and what makes it part of the app (page/).
    private static func index(_ f: URL) throws -> Data {
        let s = try String(contentsOf: f, encoding: .utf8)
        return Data(s.replacingOccurrences(of: "</head>", with: "<link rel=\"stylesheet\" href=\"page/native.css\">\n</head>").replacingOccurrences(of: "</body>", with: "<script src=\"page/native.js\"></script>\n</body>").utf8)
    }

    /// "bytes=100-199" or "bytes=100-"
    private static func range(_ s: String) -> Range<Int>? {
        let n = s.dropFirst(6).split(separator: "-", omittingEmptySubsequences: false).map { Int($0) }
        guard s.hasPrefix("bytes="), n.count == 2, let a = n[0], a >= 0 else { return nil }; let b = n[1].map { $0 + 1 } ?? Int.max; return a < b ? a..<b : nil
    }

    private static func head(_ q: URLRequest, _ code: Int, _ n: Int, _ r: Range<Int>? = nil, of total: Int = 0) -> HTTPURLResponse {
        let kind = ["html": "text/html; charset=utf-8", "js": "text/javascript; charset=utf-8", "css": "text/css; charset=utf-8", "json": "application/json", "webp": "image/webp", "mp3": "audio/mpeg", "mp4": "video/mp4", "woff2": "font/woff2", "jpg": "image/jpeg", "png": "image/png", "svg": "image/svg+xml"][q.url!.pathExtension] ?? "application/octet-stream"
        var h = ["Content-Type": kind, "Content-Length": "\(n)", "Accept-Ranges": "bytes", "Cache-Control": "no-store"]; if let r { h["Content-Range"] = "bytes \(r.lowerBound)-\(r.upperBound - 1)/\(total)" }
        return HTTPURLResponse(url: q.url!, statusCode: code, httpVersion: "HTTP/1.1", headerFields: h)!
    }
}
