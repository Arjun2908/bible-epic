import SwiftUI

@main struct EmmausApp: App {
    @UIApplicationDelegateAdaptor(Turning.self) private var turning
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
            .sheet(isPresented: $app.shelf) { DownloadsScreen(downloads: app.downloads, films: app.films) }
    }
}

/// Between the page and what the phone does itself.
@MainActor final class Emmaus: ObservableObject {
    static let shared = Emmaus()
    let page = Page(), voice = Voice(), downloads = Downloads(), films = Films()
    @Published private(set) var face = Face()
    @Published private(set) var sheet = Sheet()
    @Published var open = false
    @Published var shelf = false
    private var at: (i: Int, t: Double, on: Bool, until: (Int, Double)?, told: TimeInterval)?
    private var turn = 0 // one more each time the app sleeps or wakes, so that what was begun before knows that it is late
    private var slept = false // the page has let go of a film that was paused
    private var away = false  // the app has been in the background, and the server of the kept films is gone
    private var resume: (i: Int, t: Double, on: Bool)? // where the page has to go as soon as it can
    private let wheel = UISelectionFeedbackGenerator()
    private var watching: [NSObjectProtocol] = []

    private init() {
        films.changed = { [weak self] in Task { await self?.tellFilms() } }
        page.heard = { [weak self] in self?.heard($0) }
        func on(_ n: Notification.Name, _ f: @escaping @MainActor (Emmaus) -> Void) { watching.append(NotificationCenter.default.addObserver(forName: n, object: nil, queue: .main) { _ in MainActor.assumeIsolated { f(Emmaus.shared) } }) }
        on(UIApplication.didEnterBackgroundNotification) { $0.asleep() }
        on(UIApplication.didBecomeActiveNotification) { $0.awake() }
        on(UIAccessibility.voiceOverStatusDidChangeNotification) { $0.reader() }
    }

    private func heard(_ m: [String: Any]) {
        func json<T: Decodable>(_ k: String, _: T.Type) -> T? { (m[k] as? String).flatMap { try? JSONDecoder().decode(T.self, from: Data($0.utf8)) } }
        switch m["do"] as? String {
        case "ready": Log.note("page: ready"); reader(); if UserDefaults.standard.string(forKey: "tour") == "again" { page.run("Hints.again(); Welcome.open()") }; Task { await tellFilms(); await downloads.resume(); if let r = resume { await wake(r) } else if voice.state != .off, UIApplication.shared.applicationState == .active { await meet(turn) } }
        case "face":
            guard let f = json("face", Face.self) else { return Log.note("page: a face that cannot be read") }
            UIApplication.shared.isIdleTimerDisabled = f.awake
            if f.items.map(\.id) != face.items.map(\.id) { Log.note("controls: \(f.items.map(\.id).joined(separator: " ")) bar \(f.bar)") }
            withAnimation(.smooth(duration: 0.38)) { face = f }
        case "sheet":
            if let s = json("sheet", Sheet.self) { sheet = s; if !open { open = true; Log.note("sheet: \(s.title), \(s.rows.count) rows") } } else { open = false }
        case "at":
            guard let i = (m["i"] as? NSNumber)?.intValue, let t = (m["t"] as? NSNumber)?.doubleValue else { at = nil; return }
            at = (i, t, (m["on"] as? NSNumber)?.boolValue ?? false, (m["until"] as? [NSNumber]).flatMap { $0.count == 2 ? ($0[0].intValue, $0[1].doubleValue) : nil }, ProcessInfo.processInfo.systemUptime)
            if at!.on { voice.warm(i, t) }
        case "tick": wheel.selectionChanged(); wheel.prepare()
        case "turn": Turning.to((m["on"] as? NSNumber)?.boolValue ?? false)
        case "part": Log.note("awake: a hand was quicker"); voice.leave()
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
    private func tellFilms(again: Bool = false) async { let m = await films.open(again: again); await page.ask("if (typeof iphone === 'object' && iphone) iphone.films(m)", ["m": m]) }
    private func reader() { page.run("iphone.reader(\(UIAccessibility.isVoiceOverRunning || UserDefaults.standard.bool(forKey: "reader")))") }
    func sheetGone() { page.run("iphone.shut()") }

    // MARK: a locked phone. The page sleeps and its film stops, so the narration goes on by itself from the same second

    private func asleep() {
        away = true; turn += 1; let mine = turn; guard at != nil || voice.state != .off else { return }
        if voice.state == .off, let a = at, a.on { let t = a.t + min(1, ProcessInfo.processInfo.systemUptime - a.told); Log.note("asleep: the voice goes on from \(a.i) \(t.short)"); voice.until = a.until; voice.speak(a.i, at: t) }
        let on = voice.state != .off; slept = !on; if !on { Log.note("asleep: paused, so nothing goes on") }
        Task { // the page's film would keep the lock screen for itself, and could be started there. It says that it has stopped only while the page is kept awake a little
            let r = await page.ask("Moment.sleep(true); await new Promise(r => setTimeout(r, \(on ? 4000 : 300))); return document.hidden + ' ' + $('film').readyState"); guard mine == turn else { return }
            await page.view.setAllMediaPlaybackSuspended(true); guard mine == turn else { return page.view.setAllMediaPlaybackSuspended(false) { } }
            Log.note("asleep: the film is let go, \(r ?? "no answer")"); if on { voice.shout() }
        }
    }

    private func awake() {
        turn += 1; let mine = turn; page.view.setAllMediaPlaybackSuspended(false)
        Task { await downloads.resume() }; guard away else { return }; away = false; let quiet = voice.i == nil, paused = slept; slept = false
        Task { await tellFilms(again: true); if quiet { if paused, let a = at { await wake((a.i, a.t, false)) } } else { await meet(mine) } }
    }

    /// The voice goes on speaking while the page makes the film ready a little ahead of it. When the voice gets there, the film goes on in its place.
    private func meet(_ mine: Int) async {
        for n in 1...3 {
            guard mine == turn, voice.state != .off, let i = voice.i else { break }
            let from = voice.now, r = await page.ask("return typeof iphone === 'object' ? await iphone.meet(i, t) : undefined", ["i": i, "t": from]); guard mine == turn, voice.i != nil else { return }
            guard let r else { return Log.note("awake: the page is not there yet, the voice goes on") } // it says ready, and then they meet
            guard let x = (r as? NSNumber)?.doubleValue else { break }
            if voice.i != i || voice.now > x + 0.2 { Log.note("awake: missed at \(x.short), try \(n)"); continue }
            while mine == turn, voice.i == i, voice.state != .off, voice.now < x - 0.1 { try? await Task.sleep(for: .milliseconds(12)) }
            guard mine == turn, voice.i == i, voice.state != .off else { break }
            LockScreen.shared.deaf = true; let ok = await page.ask("return await iphone.join()") as? Bool ?? false; Log.note("awake: the film goes on at \(i) \(x.short), \(ok ? "" : "late, ")the voice was at \(voice.now.short)")
            at = (i, x, true, nil, ProcessInfo.processInfo.systemUptime); await voice.fade(); try? await Task.sleep(for: .seconds(1)); LockScreen.shared.deaf = false; return
        }
        guard mine == turn, let i = voice.i else { return }; let t = voice.now, on = voice.state != .off || LockScreen.shared.cut; voice.leave()
        at = (i, t, on, nil, ProcessInfo.processInfo.systemUptime); Log.note("awake: the page takes over at \(i) \(t.short)\(on ? "" : ", paused")"); await wake((i, t, on))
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

/// The film is wide, so the whole film turns the screen, however the phone is held. When the phone has followed, or has gone back, it decides again by itself.
@MainActor final class Turning: NSObject, UIApplicationDelegate {
    private static var mask = UIInterfaceOrientationMask.allButUpsideDown, wide = false, was = UIDeviceOrientation.unknown

    func application(_ a: UIApplication, didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]? = nil) -> Bool {
        UIDevice.current.beginGeneratingDeviceOrientationNotifications()
        NotificationCenter.default.addObserver(forName: UIDevice.orientationDidChangeNotification, object: nil, queue: .main) { _ in MainActor.assumeIsolated { Turning.held() } }
        return true
    }
    func application(_ a: UIApplication, supportedInterfaceOrientationsFor w: UIWindow?) -> UIInterfaceOrientationMask { Self.mask }

    func application(_ a: UIApplication, handleEventsForBackgroundURLSession id: String, completionHandler: @escaping () -> Void) { Emmaus.shared.films.finished = completionHandler }

    static func to(_ y: Bool) {
        wide = y; was = UIDevice.current.orientation; set(y ? .landscape : .portrait)
        if !y { Task { try? await Task.sleep(for: .seconds(1)); if !wide { held() } } }
    }
    private static func held() {
        guard mask != .allButUpsideDown else { return }; let o = UIDevice.current.orientation
        if wide ? o.isLandscape : (o == .portrait || (o.isLandscape && !was.isLandscape)) { set(.allButUpsideDown) }
    }
    private static func set(_ m: UIInterfaceOrientationMask) {
        mask = m; guard let s = UIApplication.shared.connectedScenes.compactMap({ $0 as? UIWindowScene }).first else { return }
        s.keyWindow?.rootViewController?.setNeedsUpdateOfSupportedInterfaceOrientations()
        if m != .allButUpsideDown { s.requestGeometryUpdate(.iOS(interfaceOrientations: m)) { Log.note("turn: \($0)") } }
    }
}
