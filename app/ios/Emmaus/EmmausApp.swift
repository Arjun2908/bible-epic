import SwiftUI

@main struct EmmausApp: App {
    var body: some Scene { WindowGroup { Root().ignoresSafeArea().background(.black) } }
}

/// The canvas is the app. `-probe film` or `-probe narration` opens a feasibility test instead (see Probe.swift).
struct Root: View {
    var body: some View {
        switch Probe.name {
        case "film": FilmProbe()
        case "narration": NarrationProbe()
        default: CanvasScreen(page: Probe.page)
        }
    }
}
