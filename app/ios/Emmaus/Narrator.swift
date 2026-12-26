import AVFoundation
import MediaPlayer

/// Narration that goes on when the screen is locked. Needs the "audio" background mode in Info.plist.
@MainActor final class Narrator {
    private(set) var player: AVAudioPlayer?

    func play(_ data: Data, title: String, category: AVAudioSession.Category = .playback) throws {
        let s = AVAudioSession.sharedInstance()
        try s.setCategory(category, mode: category == .playback ? .spokenAudio : .default)
        try s.setActive(true)
        let p = try AVAudioPlayer(data: data)
        p.numberOfLoops = -1
        p.play()
        player = p
        let c = MPRemoteCommandCenter.shared()
        c.playCommand.addTarget { _ in p.play() ? .success : .commandFailed }
        c.pauseCommand.addTarget { _ in p.pause(); return .success }
        MPNowPlayingInfoCenter.default().nowPlayingInfo = [MPMediaItemPropertyTitle: title, MPMediaItemPropertyPlaybackDuration: p.duration, MPNowPlayingInfoPropertyElapsedPlaybackTime: 0, MPNowPlayingInfoPropertyPlaybackRate: 1]
    }
}
