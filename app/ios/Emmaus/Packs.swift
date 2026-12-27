import Foundation
#if canImport(FoundationNetworking)
import FoundationNetworking
#endif

/// The data packs. The page reads them in pieces; every piece that was fetched stays on the phone.
/// A kept pack is a file with holes in it, and the book says which ranges are filled.
actor Packs {
    static let shared = Packs(from: Place.data, in: .applicationSupportDirectory.appending(path: "packs"))
    static let limit = 400_000_000 // for what was only passed by. Parts that the user keeps do not count

    /// What every part needs besides its own packs.
    static let common = ["index.json", "micro.webp", "start.webp", "faces.webp", "echo.webp", "find.json"]
    static func names(_ part: Int) -> [String] { ["p", "h", "m", "a"].map { "\($0)/\(part).webp" } }

    struct Missing: Error { let path: String, code: Int }

    private struct Pack: Codable {
        var total: Int, have: [Range<Int>] = [], used = Date()
        var bytes: Int { have.reduce(0) { $0 + $1.count } }
        func holds(_ r: Range<Int>) -> Bool { r.isEmpty || have.contains { $0.lowerBound <= r.lowerBound && $0.upperBound >= r.upperBound } }
        /// The first stretch that is not here yet, `most` bytes at once.
        func hole(_ most: Int) -> Range<Int>? {
            let a = have.first?.lowerBound == 0 ? have[0].upperBound : 0, b = have.first { $0.lowerBound > a }?.lowerBound ?? total
            return a < total ? a..<min(b, a + most) : nil
        }
        mutating func add(_ r: Range<Int>) {
            var out: [Range<Int>] = []
            for q in (have + [r]).sorted(by: { $0.lowerBound < $1.lowerBound }) {
                if let l = out.last, q.lowerBound <= l.upperBound { out[out.count - 1] = l.lowerBound..<max(l.upperBound, q.upperBound) } else { out.append(q) }
            }
            have = out
        }
    }
    private struct Book: Codable { var wanted: Set<Int> = [], packs: [String: Pack] = [:] }

    private let base: URL, folder: URL, net: URLSession
    private var book: Book, saving = false, edition: Task<Void, Never>?

    init(from base: URL, in folder: URL) {
        self.base = base; self.folder = folder
        let c = URLSessionConfiguration.ephemeral; c.timeoutIntervalForRequest = 20; c.httpMaximumConnectionsPerHost = 8; c.urlCache = nil
        net = URLSession(configuration: c)
        book = (try? Data(contentsOf: folder.appending(path: "book.json"))).flatMap { try? JSONDecoder().decode(Book.self, from: $0) } ?? Book()
        var f = folder, out = URLResourceValues(); out.isExcludedFromBackup = true
        try? FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true); try? f.setResourceValues(out)
    }

    /// A range of a pack, or all of it: from the phone if it is here, else from the network.
    func read(_ path: String, _ range: Range<Int>? = nil) async throws -> (data: Data, total: Int) {
        if base.isFileURL { return try slice(base.appending(path: path), range) }
        if edition == nil { edition = Task { await renew() } }
        await edition?.value
        if let p = book.packs[path], p.holds(range?.clamped(to: 0..<p.total) ?? 0..<p.total), let d = try? slice(file(path), range ?? 0..<p.total) {
            book.packs[path]?.used = Date(); return (d.data, p.total)
        }
        let (d, start, total) = try await fetch(path, range); store(path, d, at: start, of: total)
        guard let r = range?.clamped(to: 0..<total), start != r.lowerBound || d.count > r.count else { return (d, total) }
        return (d.subdata(in: r.lowerBound - start..<min(r.upperBound - start, d.count)), total) // the server sent more than was asked
    }

    // MARK: parts that the user keeps

    var wanted: Set<Int> { book.wanted }

    /// How large a part is, and how much of it (and of what every part needs) still has to be fetched.
    func size(_ part: Int) async throws -> (all: Int, left: Int) {
        var all = 0, left = 0
        for n in Self.common { let p = try await head(n); left += p.total - p.bytes }
        for n in Self.names(part) { let p = try await head(n); all += p.total; left += p.total - p.bytes }
        return (all, left)
    }

    /// Fills every hole of a part. It can be stopped at any time and goes on where it was.
    func keep(_ part: Int, _ said: @Sendable (_ done: Int, _ of: Int) -> Void) async throws {
        book.wanted.insert(part); write()
        let all = try await size(part).left; var done = 0
        for n in Self.common + Self.names(part) {
            while let r = try await head(n).hole(1 << 21) {
                try Task.checkCancellation(); _ = try await read(n, r); guard try await head(n).holds(r) else { throw CocoaError(.fileWriteOutOfSpace) }
                done += r.count; said(done, all)
            }
        }
        write()
    }

    func whole(_ part: Int) -> Bool { (Self.common + Self.names(part)).allSatisfy { book.packs[$0].map { $0.bytes >= $0.total } ?? false } }

    func remove(_ part: Int) {
        book.wanted.remove(part)
        for n in Self.names(part) where !n.hasPrefix("m/") { drop(n) } // m/ is small and the whole canvas needs it
        write()
    }

    // MARK: inside

    private func file(_ path: String) -> URL { folder.appending(path: path) }
    private func drop(_ path: String) { try? FileManager.default.removeItem(at: file(path)); book.packs[path] = nil }

    private func head(_ path: String) async throws -> Pack {
        if let p = book.packs[path] { return p }
        _ = try await read(path, 0..<1); guard let p = book.packs[path] else { throw Missing(path: path, code: 0) }; return p
    }

    private func fetch(_ path: String, _ range: Range<Int>?, within s: Double = 20) async throws -> (Data, Int, Int) {
        var q = URLRequest(url: base.appending(path: path), timeoutInterval: s)
        if let range { q.setValue("bytes=\(range.lowerBound)-\(range.upperBound - 1)", forHTTPHeaderField: "Range"); q.setValue("identity", forHTTPHeaderField: "Accept-Encoding") }
        let (d, r) = try await net.data(for: q); let code = (r as? HTTPURLResponse)?.statusCode ?? 0
        if code == 206, let said = (r as? HTTPURLResponse)?.value(forHTTPHeaderField: "Content-Range") { // bytes 100-199/5000
            let n = said.split { !$0.isNumber }.compactMap { Int($0) }; if n.count == 3 { return (d, n[0], n[2]) }
        }
        guard code == 200 else { throw Missing(path: path, code: code) }
        return (d, 0, d.count)
    }

    /// A new edition of the list moves every byte in the packs, so what was kept from the old one has to go. Kept parts are then fetched again.
    private func renew() async {
        guard let new = try? await fetch("index.json", nil, within: 5).0 else { return Log.note("packs: no connection, using what is on the phone") }
        if let old = book.packs["index.json"], (try? slice(file("index.json"), 0..<old.total).data) == new { return trim() }
        for n in Array(book.packs.keys) { drop(n) }
        store("index.json", new, at: 0, of: new.count); write(); Log.note("packs: a new edition")
    }

    private func trim() {
        let safe = Set(Self.common + book.wanted.flatMap(Self.names)); var sum = 0
        for (n, p) in book.packs.filter({ !safe.contains($0.key) }).sorted(by: { $0.value.used > $1.value.used }) { sum += p.bytes; if sum > Self.limit { drop(n) } }
    }

    private func slice(_ f: URL, _ range: Range<Int>?) throws -> (data: Data, total: Int) {
        let h = try FileHandle(forReadingFrom: f); defer { try? h.close() }
        let n = Int(try h.seekToEnd()), r = (range ?? 0..<n).clamped(to: 0..<n); try h.seek(toOffset: UInt64(r.lowerBound))
        return (try h.read(upToCount: r.count) ?? Data(), n)
    }

    private func store(_ path: String, _ d: Data, at start: Int, of total: Int) {
        let f = file(path), m = FileManager.default
        do {
            if !m.fileExists(atPath: f.path) { try m.createDirectory(at: f.deletingLastPathComponent(), withIntermediateDirectories: true); _ = m.createFile(atPath: f.path, contents: nil) }
            let h = try FileHandle(forWritingTo: f); defer { try? h.close() }
            try h.seek(toOffset: UInt64(start)); try h.write(contentsOf: d)
        } catch { return Log.note("packs: could not keep \(path): \(error)") }
        var p = book.packs[path] ?? Pack(total: total); p.total = total; p.used = Date(); p.add(start..<start + d.count); book.packs[path] = p
        if !saving { saving = true; Task { try? await Task.sleep(for: .seconds(1)); saving = false; write() } }
    }

    private func write() { try? JSONEncoder().encode(book).write(to: folder.appending(path: "book.json"), options: .atomic) }
}
