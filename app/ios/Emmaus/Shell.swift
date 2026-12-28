import SwiftUI
import UIKit

/// The page on the whole screen, and the system's tab bar over it. The bar belongs to a real tab bar controller, because only there it is made of Liquid Glass.
/// Its screens are empty and clear: the page itself changes, so nothing is loaded twice and a film never leaves the window.
final class Shell: UIViewController, UITabBarControllerDelegate {
    private let app: Emmaus, tabs = UITabBarController()
    private var told: CGFloat = 0

    init(_ app: Emmaus) { self.app = app; super.init(nibName: nil, bundle: nil) }
    required init?(coder: NSCoder) { fatalError() }

    private final class Through: UIView { // a touch goes to the bar if it meets one of its buttons, and else to the page
        var bar: () -> UITabBar? = { nil }; weak var web: UIView?
        override func hitTest(_ p: CGPoint, with e: UIEvent?) -> UIView? {
            if let b = bar(), let hit = b.hitTest(convert(p, to: b), with: e), hit !== b { return hit }
            return web.flatMap { $0.hitTest(convert(p, to: $0), with: e) }
        }
    }
    private final class Clear: UIViewController { override func viewDidLoad() { view.backgroundColor = .clear; view.isAccessibilityElement = false } }

    override func loadView() {
        let v = Through(); v.backgroundColor = .black; v.web = app.page.view; v.bar = { [weak self] in self.flatMap { $0.tabs.isTabBarHidden ? nil : $0.tabs.tabBar } }; view = v
    }

    override func viewDidLoad() {
        super.viewDidLoad(); let web = app.page.view
        web.frame = view.bounds; web.autoresizingMask = [.flexibleWidth, .flexibleHeight]; view.addSubview(web)
        func tab(_ id: String, _ title: String, _ icon: String) -> UITab { UITab(title: title, image: UIImage(systemName: icon), identifier: id) { _ in Clear() } }
        UITabBarItem.appearance().setTitleTextAttributes([.foregroundColor: UIColor.white], for: .normal); overrideUserInterfaceStyle = .dark
        tabs.tabs = [tab("home", "Story", "book"), tab("canvas", "Canvas", "square.grid.3x3"), tab("land", "Land", "map"), tab("people", "People", "person.crop.square"),
                     UISearchTab { _ in Clear() }]
        tabs.delegate = self; tabs.tabBar.tintColor = .white; addChild(tabs); tabs.view.frame = view.bounds; tabs.view.autoresizingMask = [.flexibleWidth, .flexibleHeight]
        tabs.view.backgroundColor = .clear; view.addSubview(tabs.view); tabs.didMove(toParent: self)
    }

    override func viewDidLayoutSubviews() { super.viewDidLayoutSubviews(); measure() }
    /// The page leaves room for the bar.
    private func measure() {
        guard !tabs.isTabBarHidden else { return }; let h = view.bounds.height - tabs.tabBar.frame.minY
        if h > 40, h < 200, h != told { told = h; Log.note("tab bar: \(Int(h)) points high"); app.room(h) }
    }

    func show(_ f: Face) {
        if tabs.isTabBarHidden == f.bar { tabs.setTabBarHidden(!f.bar, animated: true); if f.bar { DispatchQueue.main.async { self.measure() } } }
        if let t = tabs.tabs.first(where: { $0.identifier == f.tab }), tabs.selectedTab !== t { tabs.selectedTab = t }
    }

    func tabBarController(_ c: UITabBarController, shouldSelectTab t: UITab) -> Bool {
        if t is UISearchTab { app.go("find"); return false }
        app.go(t.identifier); return true
    }
}

struct ShellView: UIViewControllerRepresentable {
    @ObservedObject var app: Emmaus
    func makeUIViewController(context: Context) -> Shell { Shell(app) }
    func updateUIViewController(_ s: Shell, context: Context) { s.show(app.face) }
}
