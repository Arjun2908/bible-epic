import Foundation

/// The story as the packs tell it: what the app must know by itself when the page sleeps, as on a locked phone.
struct Story {
    struct Unit { let i: Int, part: Int, id: String, title: String, ref: String, count: Int, first: Int, seconds: Double, bytes: Range<Int>; var blank: Bool { seconds < 0 } }
    let parts: [(title: String, ref: String, companion: Bool)], units: [Unit]

    @MainActor private static var known: Story?
    @MainActor private static var episodes: [Int: Episode] = [:]

    @MainActor static func shared() async throws -> Story {
        if let known { return known }
        let s = try Story(await Packs.shared.read("index.json").data); known = s; return s
    }

    @MainActor static func episode(_ u: Unit) async throws -> Episode {
        if let e = episodes[u.i] { return e }
        let e = try Episode(await Packs.shared.read("p/\(u.part).webp", u.bytes).data); if episodes.count > 12 { episodes = [:] }; episodes[u.i] = e; return e
    }

    init(_ json: Data) throws {
        guard let x = try JSONSerialization.jsonObject(with: json) as? [String: Any], let parts = x["parts"] as? [[String: Any]] else { throw CocoaError(.coderReadCorrupt) }
        var units: [Unit] = [], first = 0
        for (p, part) in parts.enumerated() {
            for a in part["u"] as? [[Any]] ?? [] where a.count > 6 {
                units.append(Unit(i: units.count, part: p, id: text(a[0]), title: text(a[1]), ref: text(a[2]), count: whole(a[3]), first: first, seconds: number(a[4]), bytes: whole(a[5])..<whole(a[5]) + whole(a[6])))
                first += whole(a[3])
            }
        }
        self.units = units
        self.parts = parts.map { p in (text(p["t"]), text(p["r"]), whole(p["c"]) == 1) }
    }
}

struct Episode {
    struct Shot { let from: Double, to: Double, k: Int }
    struct Verse { let ref: String, words: String, from: Double, to: Double }
    /// About a minute of narration: an mp3 inside the pack, with its true number of samples and how many too many the encoder added.
    struct Piece { let from: Double, bytes: Range<Int>, samples: Int, extra: Int }
    let shots: [Shot], verses: [Verse], tags: [Int], pictures: [Range<Int>], pieces: [Piece]

    init(_ json: Data) throws {
        guard let d = try JSONSerialization.jsonObject(with: json) as? [String: Any], let s = d["shots"] as? [[Any]], let b = d["beats"] as? [[Any]] else { throw CocoaError(.coderReadCorrupt) }
        shots = s.map { Shot(from: number($0[0]), to: number($0[1]), k: whole($0[2])) }
        verses = b.map { v in let L = v[1] as? [[Any]] ?? []; return Verse(ref: text(v[0]), words: L.map { text($0[0]) }.joined(separator: " "), from: number(L.first?[1]), to: number(L.last?[2])) }
        tags = (d["tiles"] as? [[Any]] ?? []).map { whole($0[1]) }
        let h = (d["h"] as? [Any] ?? []).map { whole($0) }; pictures = stride(from: 0, to: h.count - 1, by: 2).map { h[$0]..<h[$0] + h[$0 + 1] }
        pieces = (d["a"] as? [[Any]] ?? []).map { Piece(from: number($0[0]), bytes: whole($0[1])..<whole($0[1]) + whole($0[2]), samples: $0.count > 3 ? whole($0[3]) : 0, extra: $0.count > 4 ? whole($0[4]) : 0) }
    }

    /// The same rules as the page's sync() in walk.js.
    func shot(_ t: Double) -> Int { shots.lastIndex { $0.from <= t } ?? 0 }
    func verse(_ t: Double) -> Int { var b = 0; while b + 1 < verses.count, verses[b].to + 0.35 < t { b += 1 }; return b }
}

private func number(_ x: Any?) -> Double { (x as? NSNumber)?.doubleValue ?? 0 }
private func whole(_ x: Any?) -> Int { (x as? NSNumber)?.intValue ?? 0 }
private func text(_ x: Any?) -> String { x as? String ?? "" }
