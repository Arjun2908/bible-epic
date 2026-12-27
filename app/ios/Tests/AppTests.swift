import XCTest

/// Uses the app like a hand would, in a simulator, with check/server.py beside it. What the app itself says is printed by check/run.sh.
final class AppTests: XCTestCase {
    let app = XCUIApplication(), front = XCUIApplication(bundleIdentifier: "com.apple.springboard"), host = "http://localhost:8805"
    var page: XCUIElement { app.webViews.firstMatch }

    override func setUp() { continueAfterFailure = true; XCUIDevice.shared.orientation = .portrait; app.launchArguments = ["-data", host] }

    // MARK: hands

    @discardableResult func mac(_ path: String, _ body: String = "") -> String {
        var r = URLRequest(url: URL(string: host + path)!, timeoutInterval: 60); r.httpMethod = "POST"; r.httpBody = Data(body.utf8)
        let s = DispatchSemaphore(value: 0); var out = ""
        URLSession.shared.dataTask(with: r) { d, _, _ in out = d.map { String(decoding: $0, as: UTF8.self) } ?? ""; s.signal() }.resume(); s.wait(); return out
    }
    func shot(_ n: String) { mac("/shot?" + n) }
    func say(_ s: String) { mac("/say", "TEST " + s) }
    func wait(_ s: Double) { Thread.sleep(forTimeInterval: s) }
    func tap(_ x: Double = 0.5, _ y: Double = 0.45) { app.coordinate(withNormalizedOffset: CGVector(dx: x, dy: y)).tap() }
    func drag(_ x0: Double, _ y0: Double, _ x1: Double, _ y1: Double) { app.coordinate(withNormalizedOffset: CGVector(dx: x0, dy: y0)).press(forDuration: 0.05, thenDragTo: app.coordinate(withNormalizedOffset: CGVector(dx: x1, dy: y1))) }
    /// The verse that the page shows, such as "Revelation 19:11".
    var verse: String { page.staticTexts.matching(NSPredicate(format: "label MATCHES %@", "[1-3A-Z][A-Za-z ]+ [0-9]+:[0-9–]+ ?")).allElementsBoundByIndex.map(\.label).first ?? "none" }

    func home() { app.launch(); atHome() }
    func atHome() {
        XCTAssert(page.waitForExistence(timeout: 30)); wait(6); if !page.buttons["Begin at the beginning"].exists { tap(0.5, 0.3) } // a touch cuts the opening short; once the opening is over, it would go into the canvas
        XCTAssert(page.buttons["Begin at the beginning"].waitForExistence(timeout: 90), "the canvas did not open"); wait(2)
    }
    /// Goes to a verse through Find.
    func go(_ ref: String) {
        page.buttons["Find"].tap(); let f = page.searchFields.firstMatch; XCTAssert(f.waitForExistence(timeout: 10)); f.tap(); f.typeText(ref + "\n"); wait(4)
        let hit = page.buttons.matching(NSPredicate(format: "label BEGINSWITH %@", ref)).firstMatch; XCTAssert(hit.waitForExistence(timeout: 20), "\(ref) was not found"); hit.tap(); wait(4)
        XCTAssert(page.buttons["Play"].waitForExistence(timeout: 10)); say("at \(verse)")
    }
    /// Wakes the controls and pauses with the one in the middle. While a film is paused the controls stay.
    func hold() { tap(0.5, 0.2); tap(0.5, 0.5); wait(1) }
    var watch: XCUIElement { page.buttons["Watch the film from here"] }
    func film(_ n: String) -> XCUIElement { app.buttons["film " + n] }
    var leave: XCUIElement { app.buttons["Leave the film"] }

    // MARK: 1 and 2, the canvas and a film

    func testFilm() {
        home(); shot("canvas"); go("Revelation 19:11"); shot("walking")
        page.buttons["Play"].tap(); wait(8); say("narration, now at \(verse)"); page.buttons["Pause"].tap()
        XCTAssert(watch.waitForExistence(timeout: 60), "no Watch button"); let before = verse
        mac("/record?film"); watch.tap(); wait(10); shot("film upright"); mac("/record")
        hold(); XCTAssert(leave.waitForExistence(timeout: 10), "no controls"); shot("film paused"); say("controls: " + ["Previous painting", "Play", "Next painting"].map { "\($0) \(film($0).frame)" }.joined(separator: ", ") + ", bar \(app.otherElements["Place in the film"].firstMatch.frame), screen \(app.frame); buttons of the page within reach: \(page.buttons.count)"); XCTAssertEqual(page.buttons.count, 0)
        film("Next painting").tap(); wait(4); shot("next painting"); film("Play").tap(); wait(4)
        mac("/record?leave"); drag(0.5, 0.3, 0.5, 0.75); wait(4); mac("/record"); shot("left"); say("watched from \(before), back at \(verse)"); XCTAssert(verse.hasPrefix("Revelation 19"))
        XCTAssert(watch.waitForExistence(timeout: 10)); mac("/record?turn"); XCUIDevice.shared.orientation = .landscapeLeft; wait(10); shot("film sideways")
        hold(); XCTAssert(leave.waitForExistence(timeout: 10), "the turn did not open the film"); let bar = app.otherElements["Place in the film"].firstMatch; if bar.exists { let a = bar.coordinate(withNormalizedOffset: CGVector(dx: 0.7, dy: 0.5)); a.press(forDuration: 0.1, thenDragTo: bar.coordinate(withNormalizedOffset: CGVector(dx: 0.8, dy: 0.5))); wait(6); shot("film after a jump") } else { XCTFail("no bar") }
        XCUIDevice.shared.orientation = .portrait; wait(5); mac("/record"); shot("turned back"); say("turned back at \(verse)"); XCTAssertFalse(leave.exists); XCTAssert(page.buttons["Play"].exists)
    }

    func testStall() {
        app.launchArguments += ["-films", host + "/film.mp4"]; home(); go("Revelation 15:1"); XCTAssert(watch.waitForExistence(timeout: 60)); watch.tap(); wait(12)
        mac("/record?stall"); mac("/stall"); wait(90); mac("/record"); shot("after the stall"); drag(0.5, 0.3, 0.5, 0.75); wait(4); say("left at \(verse)")
    }

    /// iOS ends the page when memory runs out. The voice goes on, and the page comes back to where the voice is.
    func testPageEnds() {
        home(); go("Revelation 20:1"); page.buttons["Play"].tap(); wait(6); mac("/kill"); wait(25); shot("page came back"); say("the page came back at \(verse)")
        XCTAssert(page.buttons["Pause"].exists, "the page does not follow the voice"); XCTAssert(verse.hasPrefix("Revelation 20"))
    }

    // MARK: 3, a locked phone

    /// Started from outside, because an app that a test has started may be kept awake by the test.
    func testLocked() {
        app.launch(); app.terminate(); mac("/simctl", #"["launch","app.emmaus.Emmaus","-data","\#(host)"]"#); atHome(); go("Revelation 19:1"); page.buttons["Play"].tap(); wait(4)
        lock(12); shot("lock screen narration"); push("Next Track", title: "Babylon") { self.front.descendants(matching: .any).matching(NSPredicate(format: "label CONTAINS 'The New Jerusalem'")).firstMatch }
        shot("lock screen after Next"); pauseAndPlay("narration"); lock(30); open(); say("page now at \(verse)"); shot("page after the lock"); XCTAssert(verse.hasPrefix("Revelation 2"), "the page did not follow the voice")
        if page.buttons["Pause"].exists { page.buttons["Pause"].tap() }
        XCTAssert(watch.waitForExistence(timeout: 60)); watch.tap(); wait(8); lock(30); shot("lock screen film"); pauseAndPlay("film"); open(); shot("film after the lock"); drag(0.5, 0.3, 0.5, 0.75); wait(4); say("left at \(verse)")
    }
    func press() { XCUIDevice.shared.perform(Selector(("pressLockButton"))) }
    func lock(_ s: Double) { say("locked"); press(); wait(s); say("woken"); press(); wait(3) }
    func open() { XCUIDevice.shared.press(.home); wait(2); mac("/simctl", #"["launch","app.emmaus.Emmaus"]"#); wait(5) }
    /// Pause and Play must each turn into the other; otherwise the press did not reach the app.
    func pauseAndPlay(_ n: String) {
        push("Pause", title: "The New") { self.front.buttons["Play"] }; shot("paused on the lock screen, " + n)
        push("Play", title: "The New") { self.front.buttons["Pause"] }
    }
    /// The system gives the places on the player's card and not on the screen, so the title is looked for on a picture of the screen. The first touch,
    /// beside everything, wakes the screen if it has gone dark.
    func push(_ b: String, title: String, until done: () -> XCUIElement) {
        for n in 1...3 {
            let all = (try? front.snapshot()).map(everything) ?? []
            guard let x = all.first(where: { $0.elementType == .button && $0.label == b }), let card = all.first(where: { $0.label.contains("Revelation") }) else { say("no button \(b), only \(all.filter { $0.elementType == .button }.map(\.label))"); wait(3); continue }
            front.coordinate(withNormalizedOffset: CGVector(dx: 0.5, dy: 0.3)).tap(); let at = mac("/find", title).split(separator: " ").compactMap { Double($0) }; guard at.count == 2 else { continue }
            let H = front.frame.height, y = CGFloat(at[1]) * H - (card.frame.minY + 11) + x.frame.midY, X = x.frame.midX + 14 // the card is 14 points from the edge
            front.coordinate(withNormalizedOffset: .zero).withOffset(CGVector(dx: X, dy: y)).tap(); let ok = done().waitForExistence(timeout: 12)
            say("pressed \(b) at \(Int(X)), \(Int(y)), try \(n): \(ok ? "it worked" : "nothing happened")"); if ok { return }
        }
        XCTFail("\(b) on the lock screen did not work")
    }
    func everything(_ e: any XCUIElementSnapshot) -> [any XCUIElementSnapshot] { (e.label.isEmpty ? [] : [e]) + e.children.flatMap(everything) }

    // MARK: 4, a part kept on the phone

    func testDownloads() {
        home(); page.buttons["Keep on this phone"].tap(); let keep = app.buttons.matching(NSPredicate(format: "label BEGINSWITH 'Keep All Things New'")).firstMatch, gone = app.buttons["Remove All Things New"]
        XCTAssert(app.navigationBars["Keep on this phone"].waitForExistence(timeout: 10)); wait(2); shot("parts")
        for _ in 0..<14 where !(keep.exists && keep.isHittable) { app.swipeUp(velocity: .fast); wait(1) }
        guard keep.exists else { shot("no part"); return XCTFail("the part is not offered") }; say("offered: \(keep.label)"); shot("part offered"); keep.tap()
        XCTAssert(gone.waitForExistence(timeout: 60), "the part was not fetched"); shot("part kept"); app.buttons["Done"].tap(); app.terminate()
        mac("/away?1"); home(); shot("canvas offline"); go("Revelation 21:1"); shot("walking offline"); let a = verse; page.buttons["Play"].tap(); wait(22); shot("speaking offline"); say("offline: from \(a) to \(verse)"); XCTAssertNotEqual(a, verse)
        app.terminate(); mac("/away?0"); home(); page.buttons["Keep on this phone"].tap(); for _ in 0..<14 where !(gone.exists && gone.isHittable) { app.swipeUp(velocity: .fast); wait(1) }
        gone.tap(); XCTAssert(keep.waitForExistence(timeout: 20)); say("removed, offered again: \(keep.exists ? keep.label : "-")"); shot("part removed")
    }

    // MARK: sound and pictures of a scene, through the app's own server

    func testScene() {
        home(); page.buttons["Step inside a scene"].tap(); wait(5); shot("scenes"); let s = page.buttons.matching(NSPredicate(format: "label CONTAINS 'Genesis 1'")).firstMatch
        guard s.waitForExistence(timeout: 10) else { return XCTFail("no scenes: \(page.buttons.allElementsBoundByIndex.map(\.label))") }; s.tap(); wait(6); let a = verse; shot("inside"); wait(12); say("scene: from \(a) to \(verse)"); shot("inside later"); XCTAssertNotEqual(a, verse)
    }
}
