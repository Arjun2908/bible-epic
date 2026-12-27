import SwiftUI

/// The film, on the whole screen, held any way. It grows out of the painting on the page and goes back into it.
struct FilmScreen: View {
    @ObservedObject var cinema: Cinema
    let seat: CGRect                                // where the painting hangs on the page
    let leave: (Cinema.End) async -> CGRect?        // tells the page, and says where the painting hangs now

    @State private var open = false                 // spread over the whole screen
    @State private var away: CGRect?
    @State private var gone = false
    @State private var pull: CGFloat = 0                   // dragged down so far
    @State private var controls = false
    @State private var touched = 0
    @State private var turned = false
    @State private var hint = false

    var body: some View {
        GeometryReader { g in
            let W = g.size.width, H = g.size.height, along = H > W // on an upright phone the film lies along the phone, so that it fills the screen
            let w = along ? H : W, h = along ? W : H, wide = min(w, h * 16 / 9), home = away ?? seat
            let dark: Double = open ? 1 - min(0.7, Double(pull) / 420) : 0, size: CGFloat = open ? 1 - min(0.3, pull / 1400) : home.width / wide
            let right: CGFloat = open ? 0 : home.midX - W / 2, down: CGFloat = open ? pull : home.midY - H / 2
            ZStack {
                Color.black.opacity(dark)
                ZStack {
                    ScreenView(screen: cinema.screen)
                    if let c = cinema.cover { Image(uiImage: c).resizable().transition(.opacity) }
                }
                .animation(.easeOut(duration: 0.35), value: cinema.cover == nil)
                .frame(width: wide, height: wide * 9 / 16)
                .scaleEffect(size)
                .rotationEffect(.degrees(open && along ? 90 : 0))
                .offset(x: right, y: down)
                over(along).frame(width: w, height: h).rotationEffect(.degrees(along ? 90 : 0)).opacity(open && pull < 12 ? 1 : 0)
            }
            .frame(width: W, height: H).contentShape(Rectangle())
            .onTapGesture { if controls { controls = false } else { wake() } }
            .gesture(DragGesture(minimumDistance: 10)
                .onChanged { d in if !along || abs(d.translation.height) > abs(d.translation.width) { pull = max(0, d.translation.height) } else { pull = max(0, -d.translation.width) } } // down for the phone, or down for the film
                .onEnded { d in if pull > 90 || pull > 36 && max(d.predictedEndTranslation.height, along ? -d.predictedEndTranslation.width : 0) > 260 { cinema.close(.left) } else { withAnimation(.easeOut(duration: 0.24)) { pull = 0 } } })
            .onChange(of: along) { _, upright in if !upright { turned = true; hint = false } else if turned { cinema.close(.left) } } // only the turn itself ends it
            .onAppear {
                turned = !along; if along, !UserDefaults.standard.bool(forKey: "turned") { hint = true; UserDefaults.standard.set(true, forKey: "turned") }
                withAnimation(.timingCurve(0.45, 0, 0.15, 1, duration: 0.72)) { open = true }
            }
        }
        .ignoresSafeArea().opacity(gone ? 0 : 1).statusBarHidden(open).persistentSystemOverlays(open ? .hidden : .automatic).foregroundStyle(Paint.gesso)
        .task(id: touched) { try? await Task.sleep(for: .seconds(3)); if !Task.isCancelled, cinema.playing, !UIAccessibility.isVoiceOverRunning { controls = false } } // they stay while the film is paused
        .task { try? await Task.sleep(for: .seconds(4)); hint = false }
        .onChange(of: cinema.end) { _, end in if let end { Task { await go(end) } } }
        .accessibilityAction(.escape) { cinema.close(.left) }
    }

    private func wake() { controls = true; touched += 1 }

    private func go(_ end: Cinema.End) async {
        controls = false; away = await leave(end)
        if end != .finale { withAnimation(.timingCurve(0.45, 0, 0.15, 1, duration: 0.46)) { open = false; pull = 0 }; try? await Task.sleep(for: .milliseconds(470)) }
        withAnimation(.easeOut(duration: end == .finale ? 2.4 : 0.18)) { gone = true } // the end of a row dissolves into the whole canvas
        try? await Task.sleep(for: .seconds(end == .finale ? 2.4 : 0.2)); Emmaus.shared.cinema = nil
    }

    // MARK: our own quiet controls

    private static let tags = [("From the text", "The verse itself says what you see here. Faces, clothes and light are still the painter’s."), ("Inferred", "The verse does not describe this picture. It is a reasoned guess from the setting."), ("Imagined", "This moment is dramatized. The Bible does not describe it.")]

    private func over(_ along: Bool) -> some View {
        ZStack {
            if let t = cinema.tag, Self.tags.indices.contains(t) {
                VStack(alignment: .leading, spacing: 2) { Text(Self.tags[t].0).bold(); Text(Self.tags[t].1) }.font(.callout).frame(maxWidth: 420, alignment: .leading)
                    .padding(10).background(.black.opacity(0.6), in: .rect(cornerRadius: 6)).frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .topLeading).padding(.top, 64)
            }
            if cinema.slow, cinema.playing { Text("Loading the film").note() } else if hint { Text("Turn your phone").note() }
            if controls {
                VStack {
                    HStack { Button { cinema.close(.left) } label: { Label("Leave the film", systemImage: "chevron.left").padding(.vertical, 12) }; Spacer(); Text(cinema.title).foregroundStyle(Paint.dim) }
                    Spacer()
                    VStack(spacing: 4) { if cinema.scrub != nil { Text(cinema.verse).font(.callout) }; bar }
                }
                HStack(spacing: 56) {
                    key("chevron.left", "Previous painting") { cinema.step(-1) }
                    key(cinema.playing ? "pause.fill" : "play.fill", cinema.playing ? "Pause" : "Play") { cinema.playing ? cinema.pause() : cinema.play() }
                    key("chevron.right", "Next painting") { cinema.step(1) }
                }
            }
        }
        .padding(.horizontal, 62).padding(.vertical, 14).shadow(color: .black, radius: 5).animation(.easeOut(duration: 0.25), value: controls).buttonStyle(.plain)
    }

    private func key(_ icon: String, _ name: String, _ f: @escaping () -> Void) -> some View {
        Button { f(); wake() } label: { Image(systemName: icon).font(.system(size: 30)).frame(width: 64, height: 64).contentShape(Rectangle()) }.accessibilityLabel(name).accessibilityIdentifier("film " + name)
    }

    private var bar: some View {
        let all = Cinema.films[cinema.film].s, at = (cinema.scrub ?? cinema.time) / all
        return GeometryReader { g in
            ZStack(alignment: .leading) {
                Capsule().fill(Paint.gesso.opacity(0.35)).frame(height: 3)
                Capsule().fill(Paint.gesso).frame(width: g.size.width * min(max(at, 0), 1), height: 3)
                Circle().fill(Paint.gesso).frame(width: 13, height: 13).offset(x: g.size.width * min(max(at, 0), 1) - 6)
            }
            .frame(maxHeight: .infinity).contentShape(Rectangle())
            .gesture(DragGesture(minimumDistance: 0).onChanged { d in cinema.scrub = min(max(d.location.x / g.size.width, 0), 0.9995) * all; wake() }
                .onEnded { _ in if let s = cinema.scrub { Task { await cinema.jump(s) } }; wake() })
        }
        .frame(height: 40).accessibilityElement().accessibilityLabel("Place in the film").accessibilityValue("\(cinema.title), \(cinema.verse)")
        .accessibilityAdjustableAction { d in Task { await cinema.jump(cinema.time + (d == .increment ? 60 : -60)) } }
    }
}

private extension View { func note() -> some View { padding(.horizontal, 14).padding(.vertical, 8).background(.black.opacity(0.6), in: .capsule).frame(maxHeight: .infinity, alignment: .bottom).padding(.bottom, 56) } }

private struct ScreenView: UIViewRepresentable {
    let screen: Screen
    func makeUIView(context: Context) -> Screen { screen }
    func updateUIView(_ v: Screen, context: Context) {}
}
