import SwiftUI

@main struct EmmausApp: App {
    var body: some Scene { WindowGroup { Root() } }
}

/// The canvas is the app. A film lies over it, and the parts kept on the phone have a sheet of their own.
struct Root: View {
    @ObservedObject private var app = Emmaus.shared
    @Environment(\.scenePhase) private var phase

    var body: some View {
        ZStack {
            PageView(page: app.page)
            if let c = app.cinema { FilmScreen(cinema: c, seat: app.seat) { await app.closed(c, $0) } }
        }
        .ignoresSafeArea().background(.black).preferredColorScheme(.dark)
        .sheet(isPresented: $app.shelf) { DownloadsScreen(downloads: app.downloads) }
        .onChange(of: phase) { _, p in if p == .active { app.tellVoice(awake: true); Task { await app.downloads.resume() } } }
    }
}

/// Between the page and what the phone does better: films, narration on a locked phone, keeping parts, a tap that is felt.
@MainActor final class Emmaus: ObservableObject {
    static let shared = Emmaus()
    let page = Page(), voice = Voice(), downloads = Downloads()
    @Published var cinema: Cinema? { didSet { page.view.evaluateJavaScript("document.body.inert = \(cinema != nil)") } } // VoiceOver must not reach the page behind a film
    @Published var shelf = false
    private(set) var seat = CGRect.zero
    private let touch = UIImpactFeedbackGenerator(style: .light)

    private init() { page.heard = { [weak self] in self?.heard($0) }; voice.tell = { [weak self] in self?.tellVoice() } }

    private func heard(_ m: [String: Any]) {
        func n(_ k: String) -> Double { (m[k] as? NSNumber)?.doubleValue ?? 0 }
        func pair(_ k: String) -> (Int, Double)? { (m[k] as? [NSNumber]).flatMap { $0.count == 2 ? ($0[0].intValue, $0[1].doubleValue) : nil } }
        switch m["do"] as? String {
        case "ready": voice.turn = 0; Log.note("page: ready"); if voice.state != .off { tellVoice() }; Task { await downloads.resume() }
        case "speak":
            voice.turn = Int(n("turn")); voice.until = pair("until"); voice.only = (m["only"] as? [NSNumber]).map { Set($0.map(\.intValue)) }; voice.speak(Int(n("i")), at: n("t"))
        case "hush": voice.turn = Int(n("turn")); voice.pause()
        case "until": voice.until = pair("until")
        case "landed": touch.impactOccurred(); Log.note("page: a painting landed, tap")
        case "shelf": shelf = true
        case "film": watch(Int(n("film")), n("s"), until: pair("until"), (m["seat"] as? [NSNumber] ?? []).map(\.doubleValue))
        case let other: Log.note("page: \(other ?? "-") \(m["what"] ?? "")")
        }
    }

    private func watch(_ f: Int, _ s: Double, until: (Int, Double)?, _ q: [Double]) {
        guard cinema == nil, Cinema.films.indices.contains(f), q.count == 4 else { return }
        voice.pause(); seat = CGRect(x: q[0], y: q[1], width: q[2], height: q[3]); let c = Cinema(film: f, at: s, until: until)
        Task { await c.start(); cinema = c } // the page stands still until the painting is there to cover it
    }

    /// The page goes to the moment where the film was left, behind the film.
    func closed(_ c: Cinema, _ why: Cinema.End) async -> CGRect? {
        let r = await page.ask("return await iphone.back(f, s, why)", ["f": c.film, "s": c.time, "why": why.rawValue]) as? [String: Any]; Log.note("page: back at \(r?["at"] ?? "nowhere"), page height \(r?["tall"] ?? 0)")
        return (r?["seat"] as? [NSNumber]).flatMap { $0.count == 4 ? CGRect(x: $0[0].doubleValue, y: $0[1].doubleValue, width: $0[2].doubleValue, height: $0[3].doubleValue) : nil }
    }

    /// The page follows the voice: the words light up with it, also after it went on alone.
    func tellVoice(awake: Bool = false) {
        guard let i = voice.i, UIApplication.shared.applicationState != .background, awake || cinema == nil else { return }
        page.view.evaluateJavaScript("iphone.voice(\(voice.turn), \(i), \(voice.now), '\(voice.state.rawValue)', \(awake))")
    }
}
