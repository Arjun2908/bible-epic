import SwiftUI
import WebKit

/// The web canvas, edge to edge.
struct CanvasScreen: UIViewRepresentable {
    let page: URL

    func makeCoordinator() -> Keeper { Keeper() }

    func makeUIView(context: Context) -> WKWebView {
        let c = WKWebViewConfiguration()
        c.allowsInlineMediaPlayback = true                 // off by default on iPhone: a film would leave the page
        c.mediaTypesRequiringUserActionForPlayback = []    // lets a turn of the phone start the film with sound
        c.preferences.isElementFullscreenEnabled = false    // the page has the whole screen already; coming back from full screen left it 96 points too short
        let v = WKWebView(frame: .zero, configuration: c)
        v.scrollView.contentInsetAdjustmentBehavior = .never
        v.scrollView.bounces = false
        v.isOpaque = false
        v.backgroundColor = .black
        v.navigationDelegate = context.coordinator
        v.load(URLRequest(url: page))
        return v
    }

    func updateUIView(_ v: WKWebView, context: Context) {}

    /// iOS ends the page's process when memory runs out. The page saves the user's place, so load it again.
    final class Keeper: NSObject, WKNavigationDelegate {
        func webViewWebContentProcessDidTerminate(_ v: WKWebView) { Probe.log("page-process-ended"); v.reload() }
        func webView(_ v: WKWebView, didFailProvisionalNavigation n: WKNavigation!, withError e: Error) { Probe.log("page-failed", ["error": "\(e)"]) }
    }
}
