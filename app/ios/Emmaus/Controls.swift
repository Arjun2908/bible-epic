import SwiftUI

extension Font { static func title(_ size: CGFloat) -> Font { .custom("Marcellus-Regular", size: size) } }
extension Color { static let gold = Color(red: 0xF3 / 255, green: 0xCB / 255, blue: 0x82 / 255) }

/// The buttons that float over a painting, in Liquid Glass, each where the page keeps its place. They share one container, so that they flow into
/// one another when they are close, and when one page follows another.
struct Controls: View {
    @ObservedObject var app: Emmaus
    @Namespace private var glass

    var body: some View {
        GeometryReader { g in
            GlassEffectContainer(spacing: 14) {
                ZStack {
                    ForEach(app.face.items) { i in
                        button(i).frame(width: wide(i), height: i.h).glassEffect(look(i), in: .capsule).glassEffectID(i.id, in: glass).glassEffectTransition(.materialize)
                            .position(x: i.x + i.w / 2, y: i.y + i.h / 2)
                    }
                }
                .frame(width: g.size.width, height: g.size.height)
            }
            if !app.face.note.isEmpty {
                Text(app.face.note).font(.subheadline.weight(.medium)).multilineTextAlignment(.center).padding(.horizontal, 20).padding(.vertical, 13)
                    .glassEffect(.regular, in: .rect(cornerRadius: 24)).padding(.horizontal, 24).frame(maxWidth: 460).frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .bottom)
                    .padding(.bottom, app.face.bar ? 110 : 60).allowsHitTesting(false).transition(.opacity.combined(with: .move(edge: .bottom)))
            }
        }
        .foregroundStyle(.white).dynamicTypeSize(...DynamicTypeSize.accessibility1)
    }

    private func wide(_ i: Face.Item) -> CGFloat { i.w }

    private func look(_ i: Face.Item) -> Glass {
        switch i.kind {
        case "play", "solid": .regular.tint(.white.opacity(0.88)).interactive()     // the one thing to press on a page
        case "title": .regular
        default: .regular.interactive()
        }
    }

    @ViewBuilder private func button(_ i: Face.Item) -> some View {
        if i.kind == "title" {
            Text(i.text).font(.title(24)).foregroundStyle(Color.gold).lineLimit(1).minimumScaleFactor(0.6).padding(.horizontal, 14).accessibilityAddTraits(.isHeader)
        } else {
            Button { app.click(i.id) } label: { label(i).frame(maxWidth: .infinity, maxHeight: .infinity).contentShape(.capsule) }
                .buttonStyle(.plain).accessibilityLabel(i.label).accessibilityIdentifier(i.id)
        }
    }

    @ViewBuilder private func label(_ i: Face.Item) -> some View {
        switch i.kind {
        case "play": Image(systemName: i.icon).font(.system(size: 29, weight: .semibold)).contentTransition(.symbolEffect(.replace)).foregroundStyle(.black.opacity(0.85))
        case "solid": HStack(spacing: 9) { Image(systemName: i.icon); Text(i.text) }.font(.system(size: 18, weight: .semibold)).foregroundStyle(.black.opacity(0.85)).lineLimit(1).minimumScaleFactor(0.7)
        case "pill": HStack(spacing: 7) { if !i.icon.isEmpty { Image(systemName: i.icon) }; Text(i.text) }.font(.system(size: 16, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
        case "chip": HStack(spacing: 8) { Text(i.text); Image(systemName: i.icon).foregroundStyle(.secondary) }.font(.system(size: 15, weight: .semibold)).lineLimit(1).minimumScaleFactor(0.7)
        case "name": HStack(spacing: 9) { Text(i.text).font(.title(24)); if !i.icon.isEmpty { Image(systemName: i.icon).font(.system(size: 13, weight: .bold)).foregroundStyle(.secondary) } }.lineLimit(1).minimumScaleFactor(0.6)
        case "gold": Image(systemName: i.icon).font(.system(size: 18, weight: .semibold)).foregroundStyle(Color.gold)
        default: Image(systemName: i.icon).font(.system(size: 19, weight: .semibold))
        }
    }
}
