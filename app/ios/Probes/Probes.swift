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
    func note(_ s: String) { ask("/log", "{\"ev\":\"step\",\"from\":\"test\",\"step\":\"\(s)\"}") }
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

    // 5. Turning the phone, and filling the screen, in Safari
    func testSafariTurn() {
        browse("/probe/turn.html"); tap(safari); sleep(9); shot("turn-upright")
        XCUIDevice.shared.orientation = .landscapeLeft; sleep(10); shot("turn-sideways")
        tap(safari); sleep(4); shot("turn-page-full"); tap(safari); sleep(4); shot("turn-video-full")
        XCUIDevice.shared.orientation = .portrait; sleep(3); shot("turn-back")
    }

    // 3 and 5. The canvas, in the app and then in Safari
    func testCanvasInApp() { app.launchArguments = ["-log", "YES"]; app.launch(); sleep(7); canvas(app, "app") }
    func testCanvasInSafari() { browse("/"); canvas(safari, "safari") }

    func canvas(_ a: XCUIApplication, _ n: String) {
        let page = a.webViews.firstMatch; note("canvas " + n)
        shot(n + "-canvas-intro"); tap(a); sleep(5); shot(n + "-canvas-home"); mem(n + " home")
        page.pinch(withScale: 4, velocity: 3); sleep(2); page.pinch(withScale: 4, velocity: 3); sleep(3); shot(n + "-canvas-pinched"); mem(n + " pinched")
        js("{ const u = X.parts[36].units[0], r = rect(u, 33); setHome(false); flyTo({ x: r.x + r.w / 2, y: r.y + r.h / 2, z: W / r.w / 3 }) }", 6); shot(n + "-canvas-part"); mem(n + " part 36")
        page.pinch(withScale: 2.2, velocity: 2); sleep(3); shot(n + "-canvas-close"); tap(a); sleep(4); shot(n + "-canvas-walk")
        if n == "app" || !page.buttons["Play"].waitForExistence(timeout: 3) { tap(a, 0.5, 0.25) } else { page.buttons["Play"].tap() }
        sleep(12); shot(n + "-canvas-playing"); mem(n + " playing")
        XCUIDevice.shared.orientation = .landscapeLeft; sleep(5); shot(n + "-canvas-sideways"); mem(n + " sideways")
        XCUIDevice.shared.orientation = .portrait; sleep(4)
        note("lock " + n); lockButton(); sleep(5); shot(n + "-canvas-locked"); sleep(40); note("unlock " + n); lockButton(); sleep(2); shot(n + "-lock-screen"); XCUIDevice.shared.press(.home); sleep(2); a.activate(); sleep(5); shot(n + "-canvas-back")
        js("if (playing) stop(); probeFill(8)", 25); mem(n + " caches full, upright limits"); shot(n + "-canvas-full-caches")
        js("probeFill(18)", 25); mem(n + " caches full, sideways limits")
        sleep(5); note("canvas end " + n)
    }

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

    // 4. Narration with the screen locked, and the same without the right to play in the background
    func testNarrationLocked() {
        for control in ["NO", "YES"] {
            app.launchArguments = ["-log", "YES", "-probe", "narration", "-control", control]; app.launch(); sleep(8)
            note("lock narration, control " + control); lockButton(); sleep(4); shot("narration-locked-control-" + control); sleep(56)
            note("unlock narration, control " + control); lockButton(); sleep(2); shot("narration-lock-screen-control-" + control)
            XCUIDevice.shared.press(.home); sleep(2); app.activate(); sleep(4); app.terminate()
        }
    }
}
