import SwiftUI

/// Parts kept on the phone, for a place without a connection.
@MainActor final class Downloads: ObservableObject {
    enum State: Equatable { case unknown, away, size(all: Int, left: Int), busy(done: Int, of: Int), kept(Int) }
    struct Part: Identifiable { let id: Int, title: String, ref: String, companion: Bool }
    @Published private(set) var parts: [Part] = []
    @Published private(set) var states: [Int: State] = [:]
    private var work: [Int: Task<Void, Never>] = [:]

    func load() async {
        guard parts.isEmpty, let s = try? await Story.shared() else { return }
        parts = s.parts.enumerated().map { Part(id: $0, title: $1.title, ref: $1.ref, companion: $1.companion) }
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
                Section { Text("A part you keep can be seen, read and heard without a connection. The films and the scenes to step inside still need one.").foregroundStyle(Paint.dim) }
                section("The story, in order", false); section("The companion", true)
            }
            .scrollContentBackground(.hidden).background(Paint.ground).foregroundStyle(Paint.gesso)
            .navigationTitle("Keep on this phone").navigationBarTitleDisplayMode(.inline)
            .toolbar { Button("Done") { dismiss() } }
        }
        .tint(Paint.gesso).preferredColorScheme(.dark).task { await downloads.load() }
    }

    private func section(_ title: String, _ companion: Bool) -> some View {
        Section(title) { ForEach(downloads.parts.filter { $0.companion == companion }) { row($0) } }.listRowBackground(Paint.raised)
    }

    private func row(_ p: Downloads.Part) -> some View {
        HStack {
            VStack(alignment: .leading) { Text(p.title).font(.headline); Text(p.ref).font(.subheadline).foregroundStyle(Paint.dim) }
            Spacer()
            switch downloads.states[p.id] ?? .unknown {
            case .unknown: ProgressView().accessibilityLabel("Asking for the size")
            case .away: Text("Not reachable").foregroundStyle(Paint.dim)
            case let .size(_, left): Button(left.megabytes) { downloads.keep(p.id) }.buttonStyle(.bordered).accessibilityLabel("Keep \(p.title), \(left.megabytes)")
            case let .busy(done, all):
                ProgressView(value: Double(done), total: Double(max(all, 1))).frame(width: 70).accessibilityLabel("Fetching \(p.title)")
                Button("Stop") { downloads.remove(p.id) }.buttonStyle(.borderless).accessibilityLabel("Stop fetching \(p.title)")
            case let .kept(all):
                Text(all.megabytes).foregroundStyle(Paint.dim)
                Button("Remove") { downloads.remove(p.id) }.buttonStyle(.borderless).accessibilityLabel("Remove \(p.title)")
            }
        }
        .task { if downloads.states[p.id] == nil || downloads.states[p.id] == .away { await downloads.look(p.id) } }
    }
}

private extension Int { var megabytes: String { Int64(self).formatted(.byteCount(style: .file, allowedUnits: .mb)) } }

/// The colours of web/style.css.
enum Paint {
    static let ground = Color(red: 0x23 / 255, green: 0x2C / 255, blue: 0x27 / 255), raised = Color(red: 0x2D / 255, green: 0x38 / 255, blue: 0x31 / 255)
    static let gesso = Color(red: 0xF1 / 255, green: 0xEF / 255, blue: 0xE6 / 255), dim = Color(red: 0xB9 / 255, green: 0xC0 / 255, blue: 0xB4 / 255)
}
