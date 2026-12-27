import SwiftUI
import WebKit

/// The web canvas and the way to talk with it. The other end is web/src/native.js.
@MainActor final class Page: NSObject, WKScriptMessageHandler, WKNavigationDelegate, WKUIDelegate {
    let view: WKWebView
    private let server = PageServer()
    var heard: ([String: Any]) -> Void = { _ in }

    override init() {
        let c = WKWebViewConfiguration()
        c.setURLSchemeHandler(server, forURLScheme: "emmaus")
        c.allowsInlineMediaPlayback = true
        c.mediaTypesRequiringUserActionForPlayback = []
        c.preferences.isElementFullscreenEnabled = false // the page has the whole screen already
        view = WKWebView(frame: .zero, configuration: c)
        super.init()
        c.userContentController.add(self, name: "emmaus")
        view.scrollView.contentInsetAdjustmentBehavior = .never; view.scrollView.bounces = false
        view.isOpaque = false; view.backgroundColor = .black; view.navigationDelegate = self; view.uiDelegate = self
        #if DEBUG
        view.isInspectable = true
        #endif
        view.load(URLRequest(url: PageServer.home))
    }

    /// Runs a line of JavaScript, which may wait, and brings back what it returns.
    @discardableResult func ask(_ js: String, _ given: [String: Any] = [:]) async -> Any? {
        do { return try await view.callAsyncJavaScript(js, arguments: given, contentWorld: .page) } catch { Log.note("page: \(js.prefix(40)) failed, \((error as NSError).userInfo["WKJavaScriptExceptionMessage"] ?? error)"); return nil }
    }

    func userContentController(_ c: WKUserContentController, didReceive m: WKScriptMessage) { if let b = m.body as? [String: Any] { heard(b) } }

    /// iOS ends the page's process when memory runs out. The page keeps the user's place, so load it again.
    func webViewWebContentProcessDidTerminate(_ v: WKWebView) { Log.note("page: its process was ended, loading it again"); v.load(URLRequest(url: PageServer.home)) }
    func webView(_ v: WKWebView, didFailProvisionalNavigation n: WKNavigation!, withError e: Error) { Log.note("page: \(e)") }

    // links to other sites open in Safari
    func webView(_ v: WKWebView, decidePolicyFor a: WKNavigationAction) async -> WKNavigationActionPolicy {
        guard let u = a.request.url, u.scheme != "emmaus", u.scheme?.hasPrefix("http") == true else { return .allow }
        _ = await UIApplication.shared.open(u); return .cancel
    }
    func webView(_ v: WKWebView, createWebViewWith c: WKWebViewConfiguration, for a: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let u = a.request.url { UIApplication.shared.open(u) }; return nil
    }
}

struct PageView: UIViewRepresentable {
    let page: Page
    func makeUIView(context: Context) -> WKWebView { page.view }
    func updateUIView(_ v: WKWebView, context: Context) {}
}
