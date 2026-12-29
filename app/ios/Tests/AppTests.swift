import XCTest

/// Uses the app like a hand would, in a simulator, with check/server.py beside it. What the app itself says is printed by check/run.sh.
final class AppTests: XCTestCase {
    let app = XCUIApplication(), front = XCUIApplication(bundleIdentifier: "com.apple.springboard"), host = "http://localhost:8805"
    var page: XCUIElement { app.webViews.firstMatch }

    override func setUp() { continueAfterFailure = true; XCUIDevice.shared.orientation = .portrait; app.launchArguments = ["-data", host] }

    // MARK: hands

    @discardableResult func mac(_ path: String, _ body: String = "") -> String {
        var r = URLRequest(url: URL(string: host + path.addingPercentEncoding(withAllowedCharacters: .urlQueryAllowed)!)!, timeoutInterval: 60); r.httpMethod = "POST"; r.httpBody = Data(body.utf8)
        let s = DispatchSemaphore(value: 0); var out = ""
        URLSession.shared.dataTask(with: r) { d, _, _ in out = d.map { String(decoding: $0, as: UTF8.self) } ?? ""; s.signal() }.resume(); s.wait(); return out
    }
    func shot(_ n: String) { mac("/shot?" + n) }
    func say(_ s: String) { mac("/say", "TEST " + s) }
    func wait(_ s: Double) { Thread.sleep(forTimeInterval: s) }
    func at(_ x: Double, _ y: Double) -> XCUICoordinate { app.coordinate(withNormalizedOffset: CGVector(dx: x, dy: y)) }
    func drag(_ x0: Double, _ y0: Double, _ x1: Double, _ y1: Double) { at(x0, y0).press(forDuration: 0.05, thenDragTo: at(x1, y1)) }
    /// A glass button, by the name that the page gives it.
    func b(_ id: String) -> XCUIElement { app.buttons[id].firstMatch }
    func press(_ id: String, _ then: Double = 1.5) { XCTAssert(b(id).waitForExistence(timeout: 20), "no button \(id)"); b(id).tap(); wait(then) }
    /// The big button says this, if need be a little later: a simulator is slow.
    func shows(_ s: String) { let e = expectation(for: NSPredicate(format: "label == %@", s), evaluatedWith: b("mp")); XCTAssertEqual(XCTWaiter().wait(for: [e], timeout: 12), .completed, "the button does not say \(s)") }
    func tab(_ n: String, _ then: Double = 3) { let t = app.tabBars.buttons[n].firstMatch; XCTAssert(t.waitForExistence(timeout: 10), "no tab \(n)"); t.tap(); wait(then) }
    func shut() { let x = app.navigationBars.buttons.matching(NSPredicate(format: "label IN {'Close', 'close'}")).firstMatch; if x.exists { x.tap() } else { app.swipeDown(velocity: .fast) }; wait(1.2) }
    /// The verse that the page shows, such as "Revelation 19:11".
    var verse: String { page.staticTexts.matching(NSPredicate(format: "label MATCHES %@", "[1-3A-Z][A-Za-z ]+ [0-9]+:[0-9–-]+ ?")).allElementsBoundByIndex.map(\.label).first ?? "none" }

    /// The tour greets a new phone. All tests but one step past it.
    func home() { app.launch(); past(); XCTAssert(b("hgo").waitForExistence(timeout: 90), "the app did not open"); wait(2) }
    func past() { let s = page.buttons["Skip the tour"].firstMatch; if s.waitForExistence(timeout: 45) { s.tap(); wait(1.5) } }
    func testWelcome() {
        app.launchArguments += ["-tour", "again"]; app.launch(); let go = page.buttons["Begin"].firstMatch; XCTAssert(go.waitForExistence(timeout: 90), "no welcome"); wait(1); shot("welcome"); go.tap(); wait(1.5); shot("where to begin")
        page.buttons.matching(NSPredicate(format: "label BEGINSWITH 'With a story I know'")).firstMatch.tap(); wait(0.8); shot("flying in"); XCTAssert(b("mf").waitForExistence(timeout: 30), "the story did not open"); for n in 1...7 { wait(3); shot("first minute \(n)") }
    }

    func go(_ ref: String, _ then: Double = 6) {
        tab("Search", 2); let f = app.searchFields.firstMatch; XCTAssert(f.waitForExistence(timeout: 10), "no field to search in"); f.tap(); f.typeText(ref + "\n"); wait(4)
        let hit = app.buttons.matching(NSPredicate(format: "label BEGINSWITH %@", ref + ",")).firstMatch; XCTAssert(hit.waitForExistence(timeout: 20), "\(ref) was not found"); hit.tap(); XCTAssert(b("mp").waitForExistence(timeout: 20), "no moment"); wait(then); say("at \(verse)")
    }

    // MARK: every page, for the eye

    func testLook() {
        home(); say("tabs: \(app.tabBars.buttons.allElementsBoundByIndex.map(\.label))"); shot("story"); drag(0.85, 0.4, 0.15, 0.4); wait(4); shot("story next"); drag(0.15, 0.4, 0.85, 0.4); wait(1)
        tab("Canvas", 5); shot("canvas"); press("cecho", 3); shot("echoes"); at(0.4, 0.76).tap(); wait(2); shot("echo"); if b("ex").exists { press("ex") } else { XCTFail("the echo did not open") }
        if b("cchip").exists { press("cchip", 2) }; at(0.5, 0.45).tap(); XCTAssert(b("mp").waitForExistence(timeout: 30), "a touch on the canvas opened nothing"); wait(5); shot("canvas into a moment"); press("mx")
        tab("Land", 4); shot("land"); press("lname"); shot("roads"); shut(); tab("People"); shot("people"); at(0.27, 0.35).tap(); wait(2); shot("person"); if b("pback").exists { press("pback") } else { XCTFail("no person") }
        tab("Story"); press("htog"); shot("together"); app.swipeUp(); wait(1); shot("together large"); shut(); press("hkeep", 4); shot("keep"); shut()
        tab("Search", 3); shot("find"); let f = app.searchFields.firstMatch; if f.waitForExistence(timeout: 5) { f.tap(); f.typeText("do not be afraid\n"); wait(5); shot("find words") } else { XCTFail("no search") }; shut()
    }

    func testMoment() {
        app.launchArguments += ["-reader", "YES"]; home(); press("hgo", 8); shot("moment"); say("reading \(verse)"); let a = verse; press("mn", 5); say("next: \(verse)"); XCTAssertNotEqual(a, verse); shot("next verse")
        press("mmore", 2); shot("this painting"); app.swipeUp(); wait(1); shot("this painting large"); shut(); press("mp"); shows("Play"); shot("paused"); press("mp")
        press("mf", 4); shot("film from an upright phone"); XCTAssert(app.frame.width > app.frame.height, "the screen did not turn for the film"); drag(0.65, 0.93, 0.35, 0.93); wait(1.5); shot("film looking around"); at(0.5, 0.25).tap(); wait(1)
        press("cx", 4); XCTAssert(b("mp").waitForExistence(timeout: 15), "no way out of the film"); XCTAssert(app.frame.width < app.frame.height, "the screen did not turn back"); shot("back from the film")
        let c = verse; drag(0.75, 0.93, 0.25, 0.93); wait(1); shot("looking around"); say("after looking around: \(verse)"); page.buttons["Go to this painting"].firstMatch.tap(); wait(3); say("gone there: from \(c) to \(verse)"); XCTAssertNotEqual(c, verse); shot("gone there")
        XCUIDevice.shared.orientation = .landscapeLeft; wait(4); shot("film sideways"); XCUIDevice.shared.orientation = .portrait; XCTAssert(b("mp").waitForExistence(timeout: 20), "turned back, the words are not there"); shot("turned back")
        drag(0.5, 0.25, 0.5, 0.8); XCTAssert(b("hgo").waitForExistence(timeout: 15), "drawing it down did not close it"); XCTAssertEqual(b("hgo").label, "Continue"); shot("closed")
        go("Genesis 22:8", 0.5); press("mecho", 2); shot("its echo"); press("ex"); shot("a verse with an echo")
    }

    /// iOS ends the page when memory runs out. It comes back to the same second.
    func testPageEnds() { home(); go("Revelation 20:1"); mac("/kill"); wait(20); shot("page came back"); say("the page came back at \(verse)"); XCTAssert(verse.hasPrefix("Revelation 20"), "it is at \(verse)") }

    // MARK: a locked phone

    /// Started from outside, because an app that a test has started may be kept awake by the test.
    func testLocked() {
        app.launch(); app.terminate(); mac("/simctl", #"["launch","io.github.arjun2908.bibleepic","-data","\#(host)"]"#); past(); XCTAssert(b("hgo").waitForExistence(timeout: 90)); wait(2); go("Revelation 19:1")
        lock(25); shot("lock screen"); say("on the lock screen: \(((try? front.snapshot()).map(everything) ?? []).map(\.label).prefix(30))"); pauseAndPlay(); lock(40); open(); say("page now at \(verse)"); shot("page after the lock"); XCTAssert(verse.hasPrefix("Revelation") && !verse.hasSuffix(" 19:1"), "the page did not follow the voice"); XCTAssertEqual(b("mp").label, "Pause")
    }
    /// What was paused stays paused, whatever happens meanwhile.
    func testPaused() {
        app.launch(); app.terminate(); mac("/simctl", #"["launch","io.github.arjun2908.bibleepic","-data","\#(host)"]"#); past(); XCTAssert(b("hgo").waitForExistence(timeout: 90)); wait(2); go("Revelation 19:1"); press("mp", 0.1); XCUIDevice.shared.press(.home); wait(8); let a = verse
        lock(10); shot("lock screen, paused"); open(); wait(4); shot("paused before, paused after"); XCTAssertEqual(b("mp").label, "Play"); say("paused at \(a), now \(verse)"); press("mp", 6); shot("played again"); XCTAssertEqual(b("mp").label, "Pause")
        for n in 1...3 { XCUIDevice.shared.press(.home); wait(Double(n)); mac("/simctl", #"["launch","io.github.arjun2908.bibleepic"]"#); wait(1) }; wait(12); let c = verse; wait(9); say("in and out quickly: \(c), then \(verse)"); XCTAssertNotEqual(c, verse, "the film stands still"); shot("after going in and out")
    }
    func press() { XCUIDevice.shared.perform(Selector(("pressLockButton"))) }
    func lock(_ s: Double) { say("locked"); press(); wait(s); say("woken"); press(); wait(3) }
    func open() { XCUIDevice.shared.press(.home); wait(2); mac("/simctl", #"["launch","io.github.arjun2908.bibleepic"]"#); wait(6) }
    /// Pause and Play must each turn into the other; otherwise the press did not reach the app.
    func pauseAndPlay() { push("Pause") { self.front.buttons["Play"] }; shot("lock screen paused"); push("Play") { self.front.buttons["Pause"] } }
    /// The system gives the places on the player's card and not on the screen, so the title is looked for on a picture of the screen. The first touch,
    /// beside everything, wakes the screen if it has gone dark.
    func push(_ b: String, until done: () -> XCUIElement) {
        for n in 1...3 {
            let all = (try? front.snapshot()).map(everything) ?? []
            guard let x = all.first(where: { $0.elementType == .button && $0.label == b }), let card = all.first(where: { $0.label.contains("Revelation") }) else { say("no button \(b), only \(all.filter { $0.elementType == .button }.map(\.label))"); wait(3); continue }
            front.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.3)).tap(); let at = mac("/find", "Babylon").split(separator: " ").compactMap { Double($0) }; guard at.count == 2 else { say("the card \(card.label) is not on the picture"); continue }
            let H = front.frame.height, y = CGFloat(at[1]) * H - (card.frame.minY + 11) + x.frame.midY, X = x.frame.midX + 14 // the card is 14 points from the edge
            front.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: X, dy: y)).tap(); let ok = done().waitForExistence(timeout: 12)
            say("pressed \(b) at \(Int(X)), \(Int(y)), try \(n): \(ok ? "it worked" : "nothing happened")"); if ok { return }
        }
        XCTFail("\(b) on the lock screen did not work")
    }
    func everything(_ e: any XCUIElementSnapshot) -> [any XCUIElementSnapshot] { (e.label.isEmpty ? [] : [e]) + e.children.flatMap(everything) }

    // MARK: a part kept on the phone

    func testDownloads() {
        home(); press("hkeep", 3); let keep = app.buttons.matching(NSPredicate(format: "label BEGINSWITH 'Keep ' AND NOT (label CONTAINS 'phone')")).firstMatch; XCTAssert(keep.waitForExistence(timeout: 40), "nothing to keep"); let name = keep.label.dropFirst(5); keep.tap(); wait(1.5); shot("what to keep")
        let choice = app.buttons.matching(NSPredicate(format: "label BEGINSWITH 'Paintings and voice'")).firstMatch; XCTAssert(choice.waitForExistence(timeout: 10), "no choice"); say("offered: \(choice.label) of \(name)"); choice.tap()
        let have = app.buttons["\(name) is on this phone"].firstMatch; XCTAssert(have.waitForExistence(timeout: 120), "the part was not fetched"); shot("part kept")
        have.tap(); wait(1); let film = app.buttons.matching(NSPredicate(format: "label BEGINSWITH 'Add the film'")).firstMatch; XCTAssert(film.waitForExistence(timeout: 10), "no film to add"); say("offered: \(film.label)"); film.tap(); wait(3); shot("film on its way")
        let both = app.buttons["\(name) and its film are on this phone"].firstMatch; XCTAssert(both.waitForExistence(timeout: 400), "the film was not fetched"); shot("film kept"); shut(); app.terminate()
        mac("/away?1"); app.launchArguments += ["-films", "off"]; home(); shot("story offline"); press("hgo", 12); let a = verse; shot("moment offline"); wait(14); say("offline: from \(a) to \(verse)"); XCTAssertNotEqual(a, verse); press("mf", 8); shot("film offline"); wait(6); shot("film offline, later"); mac("/away?0")
    }
}
