import AVFoundation
import SwiftUI

/// Plays a finished film from its GitHub release address.
@MainActor final class FilmPlayer {
    let player = AVPlayer()

    /// GitHub sends the films as "application/octet-stream", so the player is told what they are.
    static func asset(_ url: URL, mime: String? = "video/mp4") -> AVURLAsset {
        AVURLAsset(url: url, options: mime.map { [AVURLAssetOverrideMIMETypeKey: $0] })
    }

    /// Opens a film and waits until it can play. Throws the player's own error if it cannot.
    func open(_ asset: AVURLAsset) async throws {
        let item = AVPlayerItem(asset: asset)
        player.replaceCurrentItem(with: item)
        for _ in 0..<600 {
            if item.status == .readyToPlay { return }
            if item.status == .failed { throw item.error ?? URLError(.unknown) }
            try await Task.sleep(for: .milliseconds(50))
        }
        throw URLError(.timedOut)
    }

    func seek(_ s: Double) async { _ = await player.seek(to: CMTime(seconds: s, preferredTimescale: 600), toleranceBefore: .zero, toleranceAfter: .zero) }
}

struct FilmView: UIViewRepresentable {
    let player: AVPlayer
    final class Layer: UIView { override class var layerClass: AnyClass { AVPlayerLayer.self } }
    func makeUIView(context: Context) -> Layer { let v = Layer(); (v.layer as! AVPlayerLayer).player = player; return v }
    func updateUIView(_ v: Layer, context: Context) {}
}
