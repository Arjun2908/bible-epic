import SwiftUI

/// Parts kept on the phone, for a place without a connection.
@MainActor final class Downloads: ObservableObject {
    enum State: Equatable { case unknown, away, size(all: Int, left: Int), busy(done: Int, of: Int), kept(Int) }
    struct Part: Identifiable { let id: Int, title: String, ref: String, companion: Bool, cover: String }
    @Published private(set) var parts: [Part] = []
    @Published private(set) var states: [Int: State] = [:]
    private var work: [Int: Task<Void, Never>] = [:]

    func load() async {
        guard parts.isEmpty, let s = try? await Story.shared() else { return }
        parts = s.parts.enumerated().map { i, p in Part(id: i, title: p.title, ref: p.ref, companion: p.companion, cover: s.units.first { $0.part == i && !$0.blank }?.id ?? "") }
    }

    func look(_ p: Int) async {
        guard work[p] == nil else { return }
        do { let s = try await Packs.shared.size(p); if work[p] == nil { states[p] = await Packs.shared.whole(p) ? .kept(s.all) : .size(all: s.all, left: s.left) } } catch { states[p] = .away }
    }

    func keep(_ p: Int) {
        guard work[p] == nil else { return }; states[p] = .busy(done: 0, of: 0); Log.note("downloads: part \(p) started")
        let night = UIApplication.shared.beginBackgroundTask() // half a minute more if the user leaves; the rest follows when the app is opened again
        work[p] = Task {
            do {
                try await Packs.shared.keep(p) { done, all in Task { @MainActor in if self.work[p] != nil { self.states[p] = .busy(done: done, of: all) } } }
                Log.note("downloads: part \(p) is on the phone")
            } catch { Log.note("downloads: part \(p) stopped, \(error)") }
            work[p] = nil; UIApplication.shared.endBackgroundTask(night); await look(p)
        }
    }

    func remove(_ p: Int) { Task { work[p]?.cancel(); await work[p]?.value; await Packs.shared.remove(p); Log.note("downloads: part \(p) removed"); await look(p) } }

    /// What was asked for and is not complete, after the app was closed or a new edition came.
    func resume() async { for p in await Packs.shared.wanted.sorted() { if await !Packs.shared.whole(p) { keep(p) } } }
}

struct DownloadsScreen: View {
    @ObservedObject var downloads: Downloads
    @ObservedObject var films: Films
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            List {
                Section { Text("A part you keep works without a connection: its paintings, verses and voice, and its film too if you like.").foregroundStyle(.secondary) }.listRowBackground(Color.clear)
                section("The story, in order", false); section("The companion", true)
            }
            .scrollContentBackground(.hidden).contentMargins(.top, 0, for: .scrollContent).listSectionSpacing(14).navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .principal) { Text("Keep on this phone").font(.title(23)).accessibilityAddTraits(.isHeader) }
                ToolbarItem(placement: .topBarTrailing) { Button(role: .close) { dismiss() } }
            }
        }
        .presentationDetents([.medium, .large]).presentationDragIndicator(.visible).preferredColorScheme(.dark).tint(.white).task { await downloads.load() }
    }

    private func section(_ title: String, _ companion: Bool) -> some View {
        Section(title) { ForEach(downloads.parts.filter { $0.companion == companion }) { row($0) } }
    }

    private func row(_ p: Downloads.Part) -> some View {
        HStack(spacing: 14) {
            Thumb(pic: "art/c/\(p.cover).webp", top: true).frame(width: 46, height: 60).clipShape(.rect(cornerRadius: 10))
            VStack(alignment: .leading) { Text(p.title).font(.body.weight(.semibold)); Text(p.ref).font(.subheadline).foregroundStyle(.secondary) }
            Spacer()
            switch downloads.states[p.id] ?? .unknown {
            case .unknown: ProgressView().accessibilityLabel("Asking for the size")
            case .away: Text("Not reachable").font(.subheadline).foregroundStyle(.secondary)
            case let .size(_, left):
                Menu {
                    Button("Paintings and voice, \(left.megabytes)", systemImage: "photo.on.rectangle") { downloads.keep(p.id) }
                    if let f = films.size(p.id) { Button("With the film, \((left + f).megabytes)", systemImage: "film") { downloads.keep(p.id); films.keep(p.id) } }
                } label: { Text("Keep") }.buttonStyle(.bordered).buttonBorderShape(.capsule).accessibilityLabel("Keep \(p.title)")
            case let .busy(done, all): stop(Double(done) / Double(max(all, 1)), p) { downloads.remove(p.id); films.remove(p.id) }
            case let .kept(all):
                if case let .busy(q) = films.state(p.id) { stop(q, p) { films.remove(p.id) } } else {
                    let f = films.state(p.id) == .kept ? films.size(p.id) ?? 0 : 0
                    Menu {
                        if f > 0 { Button("Remove only the film", systemImage: "film") { films.remove(p.id) } } else if let n = films.size(p.id) { Button("Add the film, \(n.megabytes)", systemImage: "film") { films.keep(p.id) } }
                        Button("Remove from this phone", systemImage: "trash", role: .destructive) { downloads.remove(p.id); if films.state(p.id) != .away { films.remove(p.id) } }
                    } label: { Label((all + f).megabytes, systemImage: f > 0 ? "film.circle.fill" : "checkmark.circle.fill").font(.subheadline) }.accessibilityLabel(f > 0 ? "\(p.title) and its film are on this phone" : "\(p.title) is on this phone")
                }
            }
        }
        .task { if downloads.states[p.id] == nil || downloads.states[p.id] == .away { await downloads.look(p.id) } }
    }

    private func stop(_ part: Double, _ p: Downloads.Part, _ f: @escaping () -> Void) -> some View {
        Button(action: f) { ZStack { ProgressView(value: min(1, part)).progressViewStyle(.circular); Image(systemName: "stop.fill").font(.system(size: 9)) } }.buttonStyle(.borderless).accessibilityLabel("Stop fetching \(p.title)")
    }
}

private extension Int { var megabytes: String { Int64(self).formatted(.byteCount(style: .file, allowedUnits: .mb)) } }
