import XCTest

/// Drives the simulator like a hand would. What the pages and the app see is written down by probe/server.py.
final class Probes: XCTestCase {
    let app = XCUIApplication(), safari = XCUIApplication(bundleIdentifier: "com.apple.mobilesafari"), host = "http://localhost:8805"

    override func setUp() { continueAfterFailure = true; XCUIDevice.shared.orientation = .portrait }

    @discardableResult func ask(_ path: String, _ body: String? = nil, _ wait: Double = 30) -> String {
        var r = URLRequest(url: URL(string: host + path)!, timeoutInterval: wait); if let body { r.httpMethod = "POST"; r.httpBody = Data(body.utf8) }
        let s = DispatchSemaphore(value: 0); var out = ""
        URLSession.shared.dataTask(with: r) { d, _, e in out = d.map { String(decoding: $0, as: UTF8.self) } ?? "\(e!)"; s.signal() }.resume()
        _ = s.wait(timeout: .now() + wait + 5); return out
    }
    func shot(_ n: String) { ask("/shot?" + n, "") }
    func mem(_ n: String) { ask("/mem?" + n, "", 60) }
    func js(_ code: String, _ wait: Double = 3) { ask("/cmd", code); sleep(wait) }
    func sleep(_ s: Double) { Thread.sleep(forTimeInterval: s) }
    func note(_ s: String) { ask("/log", "{\"ev\":\"step\",\"from\":\"test\",\"step\":\"\(s.replacingOccurrences(of: "\"", with: "'"))\"}") }
    func seen(_ ev: String, within s: Double) -> Bool { let end = Date() + s; while Date() < end { if ask("/seen?" + ev) == "yes" { return true }; sleep(1) }; return false }
    func tap(_ a: XCUIApplication, _ x: Double = 0.5, _ y: Double = 0.45) { a.coordinate(withNormalizedOffset: CGVector(dx: x, dy: y)).tap() }
    func browse(_ path: String) { note("safari " + path); safari.launch(); XCUIDevice.shared.system.open(URL(string: host + path)!); sleep(6) }
    func lockButton() { XCUIDevice.shared.perform(Selector(("pressLockButton"))) }

    // 1. The films in Safari
    func testSafariFilms() {
        browse("/probe/film.html?set=some"); shot("safari-film-open"); tap(safari)
        XCTAssert(seen("safari-some-done", within: 240)); shot("safari-film-some-done")
        browse("/probe/film.html?set=all"); tap(safari)
        XCTAssert(seen("safari-all-done", within: 420)); shot("safari-film-all-done")
    }

    // 5. Turning the phone, and filling the screen, in Safari. Once with a video touched by the earlier tap, once with only the narration.
    func testSafariTurn() {
        for q in ["?quiet", ""] {
            browse("/probe/turn.html" + q); tap(safari); sleep(9); shot("turn-upright" + q)
            XCUIDevice.shared.orientation = .landscapeLeft; sleep(12); shot("turn-sideways" + q)
            if q == "" { tap(safari); sleep(4); shot("turn-page-full"); tap(safari); sleep(4); shot("turn-video-full") }
            XCUIDevice.shared.orientation = .portrait; sleep(3)
        }
        shot("turn-back")
    }

    // 3 and 5. The canvas, in the app and then in Safari
    func testCanvasInApp() { app.launchArguments = ["-log", "YES"]; app.launch(); sleep(7); canvas(app, "app") }
    func testCanvasInSafari() {
        browse("/"); tap(safari); sleep(5); safari.webViews.firstMatch.pinch(withScale: 4, velocity: 3); sleep(3); shot("safari-pinch-as-is")
        browse("/?fix"); canvas(safari, "safari")
    }

    func canvas(_ a: XCUIApplication, _ n: String) {
        let page = a.webViews.firstMatch; note("canvas " + n)
        shot(n + "-canvas-intro"); tap(a); sleep(5); shot(n + "-canvas-home"); mem(n + " home")
        page.pinch(withScale: 4, velocity: 3); sleep(3); shot(n + "-canvas-pinched"); mem(n + " pinched")
        js(Self.toRevelation, 6); shot(n + "-canvas-part"); tap(a); sleep(4); shot(n + "-canvas-walk")
        tap(a, 0.5, 0.2); sleep(12); shot(n + "-canvas-playing"); mem(n + " playing")
        XCUIDevice.shared.orientation = .landscapeLeft; sleep(5); shot(n + "-canvas-sideways"); XCUIDevice.shared.orientation = .portrait; sleep(3)
        js("if (playing) stop(); 0", 3); mem(n + " before filling"); js("probeFill(8)", 20); mem(n + " caches full, upright limits"); shot(n + "-canvas-full-caches")
        js("probeFill(18)", 20); mem(n + " caches full, sideways limits"); note("canvas end " + n)
    }
    static let toRevelation = "{ const u = X.parts[36].units[0], r = rect(u, 33); setHome(false); flyTo({ x: r.x + r.w / 2, y: r.y + r.h / 2, z: W / r.w / 1.5 }) }"

    // 3. How much canvas the page may use at once
    func testCanvasLimits() {
        app.launchArguments = ["-log", "YES", "-page", host + "/probe/limits.html"]; app.launch()
        XCTAssert(seen("limits-done", within: 150)); mem("limits"); shot("limits")
    }

    // 2. The films in the native player
    func testNativeFilms() {
        app.launchArguments = ["-log", "YES", "-probe", "film"]; app.launch()
        XCTAssert(seen("native-done", within: 600)); shot("native-films-done")
    }

    // Movie mode and the Land as they are on the page, touched like a hand would
    func testMovieInApp() { app.launchArguments = ["-log", "YES"]; app.launch(); movie(app, "app") }
    func testMovieInSafari() { browse("/?bless"); movie(safari, "safari") }

    func movie(_ a: XCUIApplication, _ n: String) {
        let page = a.webViews.firstMatch, watch = page.buttons["Watch the film from here"]
        func drag(_ x: Double, _ y0: Double, _ y1: Double) { a.coordinate(withNormalizedOffset: CGVector(dx: x, dy: y0)).press(forDuration: 0.05, thenDragTo: a.coordinate(withNormalizedOffset: CGVector(dx: x, dy: y1))) }
        func ask_(_ code: String) -> Any? { let t = ask("/ask", code); return try? JSONSerialization.jsonObject(with: Data(t.utf8), options: .fragmentsAllowed) }
        sleep(12); tap(a); sleep(7); js(Self.toRevelation, 7); tap(a); sleep(5)
        note("1 \(n): Watch button there: \(watch.waitForExistence(timeout: 25)), can be touched: \(watch.exists && watch.isHittable), at \(watch.exists ? "\(watch.frame)" : "-")"); shot(n + "-1-walk")
        tap(a, 0.5, 0.2); sleep(6) // narration, so that the turn is not the first thing the page does
        ask("/film?" + n + "-turn", ""); note("4 \(n): turned sideways"); XCUIDevice.shared.orientation = .landscapeLeft; sleep(14); shot(n + "-4-turned"); ask("/film", "")
        note("4 \(n): tapped"); tap(a, 0.5, 0.5); sleep(5); note("4 \(n): turned back"); XCUIDevice.shared.orientation = .portrait; sleep(6); shot(n + "-4-back")
        _ = watch.waitForExistence(timeout: 20); ask("/film?" + n + "-watch", ""); note("2 \(n): Watch tapped"); if watch.exists { watch.tap() }; sleep(12); shot(n + "-2-film"); ask("/film", "")
        note("3 \(n): swiped down"); ask("/film?" + n + "-leave", ""); drag(0.5, 0.35, 0.75); sleep(5); shot(n + "-3-left"); ask("/film", "")
        page.buttons["Whole Bible"].firstMatch.tap(); sleep(3); let land = page.buttons["Land"].firstMatch; land.tap(); sleep(14); shot(n + "-5-land")
        let q = ask_("(() => { const r = document.querySelector('#nav [data-m=land]').getBoundingClientRect(), b = Land.placed.find(b => !b.dot && b.who.name === 'Bethlehem') || Land.placed.find(b => b.who.name === 'Bethlehem'); return { nav: r.top + r.height / 2, x: b && b.x + b.w / 2, y: b && b.y + b.h / 2, w: b && b.w, h: b && b.h, still: Land.still, held: Land.held } })()") as? [String: Any]
        note("5 \(n): Bethlehem on the page at \(q.map { "\($0)".replacingOccurrences(of: "\n", with: " ") } ?? "not found")")
        guard let b = q, let x = b["x"] as? Double, let y = b["y"] as? Double, let nav = b["nav"] as? Double else { return XCTFail("no Bethlehem") }
        a.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: x, dy: y + land.frame.midY - nav)).tap(); sleep(4); shot(n + "-5-bethlehem")
        let panel = "({ open: !$('sheet').hidden, title: $('sh').textContent, text: $('sb').textContent.slice(0, 90), rows: $('sb').querySelectorAll('.li, button').length, tall: $('sb').scrollHeight, seen: $('sb').clientHeight, at: $('sb').scrollTop, page: [scrollY, innerWidth, visualViewport.scale] })"
        _ = ask_(panel); drag(0.5, 0.8, 0.55); sleep(3); _ = ask_(panel); shot(n + "-5-scrolled"); note("end " + n)
    }

    // 4. The screen locked for a minute. Started with simctl, because an app that a test has started may be kept awake by the test.
    func testLocked() {
        let id = "app.emmaus.Emmaus", front = XCUIApplication(bundleIdentifier: "com.apple.springboard")
        func simctl(_ a: [String]) { ask("/simctl", String(decoding: try! JSONEncoder().encode(a), as: UTF8.self)) }
        func lock(_ n: String) {
            note("lock " + n); lockButton(); sleep(4); shot("locked-" + n); sleep(56); note("wake " + n); lockButton(); sleep(5); shot("lock-screen-" + n)
            XCUIDevice.shared.press(.home); sleep(4); note("unlocked " + n)
        }
        app.launch(); app.terminate() // puts the app on the simulator
        for voice in ["none", "ambient", "playback"] {
            simctl(["launch", id, "-log", "YES", "-probe", "narration", "-voice", voice]); sleep(8); lock("native-" + voice); simctl(["terminate", id])
        }
        for n in ["app", "safari"] {
            if n == "app" { simctl(["launch", id, "-log", "YES"]) } else { simctl(["terminate", "com.apple.mobilesafari"]); simctl(["openurl", host + "/?fix"]) }
            sleep(18); tap(front); sleep(6); js(Self.toRevelation, 7); tap(front); sleep(5); tap(front, 0.5, 0.2); sleep(8); lock("canvas-" + n)
            simctl(["terminate", n == "app" ? id : "com.apple.mobilesafari"])
        }
    }
}
