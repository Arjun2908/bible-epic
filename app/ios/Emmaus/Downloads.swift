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
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        NavigationStack {
            List {
                Section { Text("A part you keep can be seen, read and heard without a connection. Its film still needs one.").foregroundStyle(.secondary) }.listRowBackground(Color.clear)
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
            case let .size(_, left): Button(left.megabytes) { downloads.keep(p.id) }.buttonStyle(.bordered).buttonBorderShape(.capsule).accessibilityLabel("Keep \(p.title), \(left.megabytes)")
            case let .busy(done, all):
                Button { downloads.remove(p.id) } label: { ZStack { ProgressView(value: Double(done), total: Double(max(all, 1))).progressViewStyle(.circular); Image(systemName: "stop.fill").font(.system(size: 9)) } }.buttonStyle(.borderless).accessibilityLabel("Stop fetching \(p.title)")
            case let .kept(all):
                Menu { Button("Remove from this phone", systemImage: "trash", role: .destructive) { downloads.remove(p.id) } } label: { Label(all.megabytes, systemImage: "checkmark.circle.fill").font(.subheadline) }.accessibilityLabel("\(p.title) is on this phone")
            }
        }
        .task { if downloads.states[p.id] == nil || downloads.states[p.id] == .away { await downloads.look(p.id) } }
    }
}

private extension Int { var megabytes: String { Int64(self).formatted(.byteCount(style: .file, allowedUnits: .mb)) } }
