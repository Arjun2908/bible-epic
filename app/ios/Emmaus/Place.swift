import Foundation
import OSLog

/// The one place that says where things are.
enum Place {
    /// The painted Bible's data (CONTRACTS.md, "Packed data"). In this order: the launch argument `-data ADDRESS`, a folder named `data`
    /// inside the app, and then the address `EmmausData` in project.yml. Put the public website there once it exists.
    static let data: URL = {
        if let u = setting("data") { return u }
        if let u = Bundle.main.url(forResource: "index", withExtension: "json", subdirectory: "data") { return u.deletingLastPathComponent() }
        return URL(string: Bundle.main.object(forInfoDictionaryKey: "EmmausData") as? String ?? "") ?? URL(string: "http://localhost:8805")!
    }()

    /// The page, the same files as the website.
    static let page = Bundle.main.resourceURL!.appending(path: "web")

    /// Where a film is. `-films ADDRESS` plays one from somewhere else, for tests.
    static func film(_ url: URL) -> URL { setting("films") ?? url }

    private static func setting(_ name: String) -> URL? { UserDefaults.standard.string(forKey: name).flatMap { URL(string: $0) } }

    static func json<T: Decodable>(_ name: String, _ type: T.Type) -> T? { (try? Data(contentsOf: page.appending(path: name))).flatMap { try? JSONDecoder().decode(type, from: $0) } }
}

/// What the app says about itself. Read it with Console, or: xcrun simctl spawn booted log stream --predicate 'subsystem == "app.emmaus"'
enum Log {
    private static let log = Logger(subsystem: "app.emmaus", category: "app")
    static func note(_ s: String) { log.notice("\(s, privacy: .public)") }
}

extension Double { var short: String { String(format: "%.2f", self) } }
