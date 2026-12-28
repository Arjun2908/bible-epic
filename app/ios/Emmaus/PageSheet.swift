import SwiftUI

/// What the page says about its sheet: a list of rows. A touch goes back by the number of the page's own button.
struct Sheet: Decodable, Equatable {
    struct Bit: Decodable, Equatable { let text: String, on: Bool }
    struct Some: Decodable, Equatable, Identifiable { let text: String, n: Int; var on: Bool?, pic: String?, value: String?, hint: String?; var id: Int { n } }
    struct Row: Decodable, Equatable, Identifiable {
        let kind: String, n: Int; var text: String?, style: String?, hint: String?, on: Bool?, off: Bool?, pic: String?, value: String?, part: Double?, bits: [Bit]?, some: [Some]?
        var id: Int { n }
    }
    var title = "", ground: [Double] = [27, 21, 14], rows: [Row] = []
    var color: Color { ground.count == 3 ? Color(red: ground[0] / 255, green: ground[1] / 255, blue: ground[2] / 255) : .black }
}

/// Find, "This painting", Together, Roads, About and the words of an unpainted part, as the system's own sheet.
/// Find covers the page, so it takes the dark colour of the painting under it. The other sheets are the system's glass.
private struct Ground: ViewModifier {
    let color: Color?
    func body(content: Content) -> some View { if let color { content.presentationBackground { Rectangle().fill(.ultraThinMaterial).overlay(color.opacity(0.8)) } } else { content } }
}

struct PageSheet: View {
    @ObservedObject var app: Emmaus
    @State private var words = ""
    @State private var size = PresentationDetent.medium
    private var find: Sheet.Row? { app.sheet.rows.first { $0.kind == "search" } }

    var body: some View {
        NavigationStack {
            Group { if let f = find { list.searchable(text: $words, prompt: f.hint ?? "").onChange(of: words) { app.type(words) }.textInputAutocapitalization(.never).autocorrectionDisabled() } else { list } }
                .navigationBarTitleDisplayMode(.inline)
                .toolbar {
                    ToolbarItem(placement: .principal) { Text(app.sheet.title).font(.title(23)).lineLimit(1).minimumScaleFactor(0.6).accessibilityAddTraits(.isHeader) }
                    ToolbarItem(placement: .topBarTrailing) { Button(role: .close) { app.open = false } }
                }
        }
        .presentationDetents(find == nil ? [.medium, .large] : [.large], selection: $size).presentationDragIndicator(.visible).preferredColorScheme(.dark).tint(.white).modifier(Ground(color: find == nil ? nil : app.sheet.color))
    }

    private var list: some View {
        ScrollView { LazyVStack(alignment: .leading, spacing: 10) { ForEach(app.sheet.rows) { RowView(row: $0, app: app) } }.padding(.horizontal, 22).padding(.bottom, 30) }.scrollDismissesKeyboard(.immediately)
    }
}

private struct RowView: View {
    let row: Sheet.Row
    let app: Emmaus

    var body: some View {
        let some = row.some ?? []
        switch row.kind {
        case "text": words
        case "head": Text(row.text ?? "").font(.headline).padding(.top, 14).accessibilityAddTraits(.isHeader)
        case "row":
            Button { app.tap(row.n) } label: {
                HStack(spacing: 14) {
                    Thumb(pic: row.pic ?? "").frame(width: 84, height: 56).clipShape(.rect(cornerRadius: 12))
                    VStack(alignment: .leading, spacing: 2) { Text(row.text ?? "").font(.body.weight(.semibold)); (row.bits ?? []).reduce(Text("")) { Text("\($0)\(Text($1.text).foregroundStyle($1.on ? AnyShapeStyle(Color.gold) : AnyShapeStyle(.secondary)))") }.font(.subheadline).multilineTextAlignment(.leading) }
                    Spacer(minLength: 0); if row.on == true { Image(systemName: "checkmark").fontWeight(.semibold) }
                }.contentShape(Rectangle())
            }.buttonStyle(.plain).padding(.vertical, 3)
        case "faces":
            ScrollView(.horizontal) { HStack(alignment: .top, spacing: 12) { ForEach(some) { s in
                Button { app.tap(s.n) } label: { VStack(spacing: 6) { Thumb(pic: s.pic ?? "", top: true).frame(width: 84, height: 104).clipShape(.rect(cornerRadius: 14)); Text(s.text).font(.footnote.weight(.medium)).multilineTextAlignment(.center).frame(width: 84) } }.buttonStyle(.plain)
            } } }.scrollIndicators(.hidden)
        case "seg":
            let now = some.first { $0.on == true }?.n ?? 0
            Picker("", selection: Binding(get: { now }, set: { app.tap($0 == 0 ? now : $0) })) { if row.off == true { Text("Off").tag(0) }; ForEach(some) { Text($0.text).tag($0.n) } }.pickerStyle(.segmented).labelsHidden().controlSize(.large)
        case "switch":
            Toggle(isOn: Binding(get: { row.on == true }, set: { _ in app.tap(row.n) })) { VStack(alignment: .leading, spacing: 2) { Text(row.text ?? "").font(.body.weight(.semibold)); Text(row.hint ?? "").font(.subheadline).foregroundStyle(.secondary) } }.tint(.gold).padding(.top, 14)
        case "nums": HStack(spacing: 40) { ForEach(some) { s in VStack(alignment: .leading) { Text(s.text).font(.system(size: 46, weight: .light)).contentTransition(.numericText()); Text(s.hint ?? "").font(.subheadline).foregroundStyle(.secondary) } } }
        case "meter": ProgressView(value: min(1, row.part ?? 0)).tint(.gold).accessibilityLabel("Part of the canvas that is lit")
        case "step": if some.count == 2 { Stepper(onIncrement: { app.tap(some[1].n) }, onDecrement: { app.tap(some[0].n) }) { HStack { Text(row.text ?? ""); Spacer(); Text(row.value ?? "").font(.title3.weight(.semibold)).monospacedDigit() } }.accessibilityValue(row.value ?? "") }
        case "select": Picker(row.text ?? "", selection: Binding(get: { row.value ?? "" }, set: { app.choose(row.n, $0) })) { ForEach(some) { Text($0.text).tag($0.value ?? "") } }.pickerStyle(.navigationLink).padding(.vertical, 6)
        case "acts": HStack(spacing: 12) { ForEach(some) { s in
            if s.on == true { Button { app.tap(s.n) } label: { Text(s.text).fontWeight(.semibold).foregroundStyle(.black).padding(.horizontal, 6) }.buttonStyle(.borderedProminent).tint(.white) } else { Button { app.tap(s.n) } label: { Text(s.text).fontWeight(.medium).padding(.horizontal, 6) }.buttonStyle(.bordered) }
        } }.controlSize(.large).buttonBorderShape(.capsule).padding(.vertical, 8)
        case "verses": ForEach(some) { s in Text("\(Text(s.hint ?? "").font(.caption.weight(.semibold)).foregroundStyle(Color.gold).baselineOffset(7)) \(Text(s.text).font(.title(21)))").lineSpacing(5).textSelection(.enabled) }
        default: EmptyView()
        }
    }

    @ViewBuilder private var words: some View {
        let t = Text(row.text ?? "")
        switch row.style {
        case "big": t.font(.title(23)).lineSpacing(3)
        case "flag": Label { t.font(.subheadline.weight(.semibold)) } icon: { Image(systemName: "paintbrush.pointed") }.padding(.horizontal, 16).padding(.vertical, 12).frame(maxWidth: .infinity, alignment: .leading).background(.quaternary, in: .rect(cornerRadius: 18))
        case "soft": t.font(.subheadline).foregroundStyle(.secondary)
        case "refl": t.font(.subheadline.weight(.semibold))
        default: t.font(.callout)
        }
    }
}

/// A painting ("s08e04b.20") from the packs, or a cover or portrait ("art/p/david.webp") from the app.
struct Thumb: View {
    let pic: String
    var top = false
    @State private var image: UIImage?

    var body: some View {
        Rectangle().fill(.quaternary).overlay(alignment: top ? .top : .center) { if let i = image { Image(uiImage: i).resizable().aspectRatio(contentMode: .fill).transition(.opacity) } }.clipped().accessibilityHidden(true)
            .task(id: pic) { let i = await Self.load(pic); if !Task.isCancelled { withAnimation(.easeOut(duration: 0.2)) { image = i } } }
    }

    private static let kept: NSCache<NSString, UIImage> = { let c = NSCache<NSString, UIImage>(); c.countLimit = 160; return c }()
    private static func load(_ pic: String) async -> UIImage? {
        guard !pic.isEmpty else { return nil }; if let i = kept.object(forKey: pic as NSString) { return i }; var i: UIImage?
        if pic.hasPrefix("art/") { i = UIImage(contentsOfFile: Place.page.appending(path: pic).path()) }
        else if let dot = pic.lastIndex(of: "."), let k = Int(pic[pic.index(after: dot)...]), let u = try? await Story.shared().units.first(where: { $0.id == pic[..<dot] }) { i = await Painting.image(u, k) }
        i = await i?.byPreparingForDisplay(); if let i { kept.setObject(i, forKey: pic as NSString) }; return i
    }
}
