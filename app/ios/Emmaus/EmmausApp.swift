import SwiftUI

@main struct EmmausApp: App {
    var body: some Scene { WindowGroup { Root() } }
}

/// The paintings, the verse and the map are the page. What floats over them is the system's own: the tab bar, the buttons and the sheets, in Liquid Glass.
struct Root: View {
    @ObservedObject private var app = Emmaus.shared

    var body: some View {
        ZStack { ShellView(app: app); Controls(app: app) }
            .ignoresSafeArea().background(.black).preferredColorScheme(.dark)
            .statusBarHidden(app.face.cine).persistentSystemOverlays(app.face.cine ? .hidden : .automatic)
            .sheet(isPresented: $app.open, onDismiss: { app.sheetGone() }) { PageSheet(app: app) }
            .sheet(isPresented: $app.shelf) { DownloadsScreen(downloads: app.downloads) }
    }
}

/// Between the page and what the phone does itself.
@MainActor final class Emmaus: ObservableObject {
    static let shared = Emmaus()
    let page = Page(), voice = Voice(), downloads = Downloads()
    @Published private(set) var face = Face()
    @Published private(set) var sheet = Sheet()
    @Published var open = false
    @Published var shelf = false
    private var at: (i: Int, t: Double, on: Bool, until: (Int, Double)?)?
    private var resume: (i: Int, t: Double, on: Bool)? // where the page has to go as soon as it can
    private let wheel = UISelectionFeedbackGenerator()
    private var watching: [NSObjectProtocol] = []

    private init() {
        page.heard = { [weak self] in self?.heard($0) }
        func on(_ n: Notification.Name, _ f: @escaping @MainActor (Emmaus) -> Void) { watching.append(NotificationCenter.default.addObserver(forName: n, object: nil, queue: .main) { _ in MainActor.assumeIsolated { f(Emmaus.shared) } }) }
        on(UIApplication.didEnterBackgroundNotification) { $0.asleep() }
        on(UIApplication.didBecomeActiveNotification) { $0.awake() }
        on(UIAccessibility.voiceOverStatusDidChangeNotification) { $0.reader() }
    }

    private func heard(_ m: [String: Any]) {
        func json<T: Decodable>(_ k: String, _: T.Type) -> T? { (m[k] as? String).flatMap { try? JSONDecoder().decode(T.self, from: Data($0.utf8)) } }
        switch m["do"] as? String {
        case "ready": Log.note("page: ready"); reader(); Task { await downloads.resume(); if let r = resume { await wake(r) } }
        case "face":
            guard let f = json("face", Face.self) else { return Log.note("page: a face that cannot be read") }
            UIApplication.shared.isIdleTimerDisabled = f.awake
            if f.items.map(\.id) != face.items.map(\.id) { Log.note("controls: \(f.items.map(\.id).joined(separator: " ")) bar \(f.bar)") }
            withAnimation(.smooth(duration: 0.38)) { face = f }
        case "sheet":
            if let s = json("sheet", Sheet.self) { sheet = s; if !open { open = true; Log.note("sheet: \(s.title), \(s.rows.count) rows") } } else { open = false }
        case "at":
            guard let i = (m["i"] as? NSNumber)?.intValue, let t = (m["t"] as? NSNumber)?.doubleValue else { at = nil; return }
            at = (i, t, (m["on"] as? NSNumber)?.boolValue ?? false, (m["until"] as? [NSNumber]).flatMap { $0.count == 2 ? ($0[0].intValue, $0[1].doubleValue) : nil })
        case "tick": wheel.selectionChanged(); wheel.prepare()
        case "shelf": shelf = true
        case let other: Log.note("page: \(other ?? "-") \(m["what"] ?? "")")
        }
    }

    // MARK: to the page

    func click(_ id: String) { page.run("iphone.click('\(id)')") }
    func go(_ tab: String) { page.run("iphone.go('\(tab)')") }
    func tap(_ n: Int) { page.run("iphone.tap(\(n))") }
    func type(_ s: String) { Task { await page.ask("iphone.type(t)", ["t": s]) } }
    func choose(_ n: Int, _ v: String) { Task { await page.ask("iphone.choose(n, v)", ["n": n, "v": v]) } }
    func room(_ h: CGFloat) { page.run("iphone.tab(\(Int(h)))") }
    private func reader() { page.run("iphone.reader(\(UIAccessibility.isVoiceOverRunning || UserDefaults.standard.bool(forKey: "reader")))") }
    func sheetGone() { page.run("iphone.shut()") }

    // MARK: a locked phone. The page sleeps and its film stops, so the narration goes on by itself from the same second

    private func asleep() { if let a = at, a.on { Log.note("asleep: the voice goes on from \(a.i) \(a.t.short)"); voice.until = a.until; voice.speak(a.i, at: a.t)
        Task { // the page's film would keep the lock screen for itself. It says that it has stopped only while the page is kept awake a little
            let r = await page.ask("Moment.sleep(true); await new Promise(r => setTimeout(r, 4000)); return document.hidden + ' ' + $('film').readyState"); await page.view.setAllMediaPlaybackSuspended(true); Log.note("asleep: the film is let go, \(r ?? "no answer")"); voice.shout()
        } } }
    private func awake() {
        page.view.setAllMediaPlaybackSuspended(false)
        Task { await downloads.resume() }
        guard let i = voice.i else { return }; let t = voice.now, on = voice.state != .off; voice.leave()
        Log.note("awake: the page takes over at \(i) \(t.short)\(on ? "" : ", paused")"); Task { await wake((i, t, on)) }
    }
    private func wake(_ r: (i: Int, t: Double, on: Bool)) async {
        resume = r; if await page.ask("iphone.wake(i, t, on); return true", ["i": r.i, "t": r.t, "on": r.on]) as? Bool == true { resume = nil }
    }
    /// iOS has ended the page. It is loaded again and goes back to the same second.
    func pageEnded() { if let a = at { resume = (a.i, a.t, a.on && UIApplication.shared.applicationState != .background) }; at = nil; open = false; face = Face() }
}

/// What the page says about its floating controls.
struct Face: Decodable, Equatable {
    struct Item: Decodable, Equatable, Identifiable { let id, kind, icon, text, label: String, x, y, w, h: CGFloat }
    var tab = "home", bar = true, cine = false, awake = false, items: [Item] = [], note = ""
}
