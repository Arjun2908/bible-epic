import AVFoundation
import MediaPlayer
import UIKit

/// Something with sound that the buttons on the lock screen can reach: the narration.
@MainActor protocol Sounding: AnyObject {
    var going: Bool { get }
    func play()
    func pause()
    func skip(_ way: Int) // an episode on or back
}

/// Title, verse and painting on the lock screen, with buttons that work.
@MainActor final class LockScreen {
    static let shared = LockScreen()
    private weak var owner: (any Sounding)?
    var deaf = false               // while the film takes over, which can look like an interruption
    private(set) var cut = false   // a call has stopped what was on. What was paused before stays paused after it
    private var picture: (key: String, art: MPMediaItemArtwork)?, watching: [NSObjectProtocol] = []

    private init() {
        let c = MPRemoteCommandCenter.shared()
        func on(_ k: MPRemoteCommand, _ what: String, _ f: @escaping (any Sounding) -> Void) {
            k.isEnabled = true
            k.addTarget { [weak self] _ in let o = self?.owner; Log.note("lock screen: \(what)\(o == nil ? ", but nothing is on" : "")"); guard let o else { return .noActionableNowPlayingItem }; f(o); return .success }
        }
        on(c.playCommand, "play") { LockScreen.shared.cut = false; $0.play() }; on(c.pauseCommand, "pause") { LockScreen.shared.cut = false; $0.pause() }
        on(c.nextTrackCommand, "next") { $0.skip(1) }; on(c.previousTrackCommand, "previous") { $0.skip(-1) }

        UIApplication.shared.beginReceivingRemoteControlEvents()
        let n = NotificationCenter.default
        watching.append(n.addObserver(forName: AVAudioSession.interruptionNotification, object: nil, queue: .main) { m in // a phone call
            let i = m.userInfo ?? [:], began = i[AVAudioSessionInterruptionTypeKey] as? UInt == AVAudioSession.InterruptionType.began.rawValue
            let resume = AVAudioSession.InterruptionOptions(rawValue: i[AVAudioSessionInterruptionOptionKey] as? UInt ?? 0).contains(.shouldResume)
            MainActor.assumeIsolated { let me = LockScreen.shared; Log.note("lock screen: an interruption \(began ? "began" : "ended")\(resume ? ", go on" : "")"); if me.deaf { return }
                if began { me.cut = me.cut || me.owner?.going == true; me.owner?.pause() } else { let go = me.cut && resume; me.cut = false; if go { me.owner?.play() } } }
        })
        watching.append(n.addObserver(forName: AVAudioSession.routeChangeNotification, object: nil, queue: .main) { m in // headphones pulled out
            guard m.userInfo?[AVAudioSessionRouteChangeReasonKey] as? UInt == AVAudioSession.RouteChangeReason.oldDeviceUnavailable.rawValue else { return }
            MainActor.assumeIsolated { LockScreen.shared.owner?.pause() }
        })
    }

    /// Sound that goes on with the screen locked and with the silent switch on.
    func take(_ o: any Sounding) throws {
        owner = o; let s = AVAudioSession.sharedInstance()
        try s.setCategory(.playback, mode: .spokenAudio); try s.setActive(true)
    }

    /// The system gives the lock screen to whoever began to play last. So begin again.
    func claim(_ o: any Sounding) throws { let c = MPNowPlayingInfoCenter.default(); c.playbackState = .stopped; c.nowPlayingInfo = nil; try take(o) }

    func leave(_ o: any Sounding) { guard owner === o else { return }; owner = nil; MPNowPlayingInfoCenter.default().nowPlayingInfo = nil }

    func show(_ o: any Sounding, title: String, verse: String, at t: Double, of s: Double, playing: Bool) {
        guard owner === o else { return }
        var i: [String: Any] = [MPMediaItemPropertyTitle: title, MPMediaItemPropertyArtist: verse, MPMediaItemPropertyAlbumTitle: "Emmaus", MPMediaItemPropertyPlaybackDuration: s,
            MPNowPlayingInfoPropertyElapsedPlaybackTime: t, MPNowPlayingInfoPropertyPlaybackRate: playing ? 1.0 : 0.0, MPNowPlayingInfoPropertyMediaType: MPNowPlayingInfoMediaType.audio.rawValue]
        if let picture { i[MPMediaItemPropertyArtwork] = picture.art }
        let c = MPNowPlayingInfoCenter.default(); c.nowPlayingInfo = i
        c.playbackState = playing ? .playing : .paused // a phone works this out from the sound; a simulator does not, and then shows nothing
    }

    /// The sound ended without being asked to, as when the next episode cannot be fetched. Play tries again.
    func stopped(_ o: any Sounding) {
        guard owner === o else { return }; let c = MPNowPlayingInfoCenter.default()
        c.nowPlayingInfo?[MPNowPlayingInfoPropertyPlaybackRate] = 0.0; c.playbackState = .paused
    }

    /// Fetches the painting; `true` when it is a new one, so that the caller shows itself again.
    func paint(_ u: Story.Unit, _ k: Int) async -> Bool {
        let key = "\(u.i).\(k)"; guard picture?.key != key, let i = await Painting.image(u, k) else { return false }
        picture = (key, Self.art(i)); return true
    }
    private nonisolated static func art(_ i: UIImage) -> MPMediaItemArtwork { MPMediaItemArtwork(boundsSize: i.size) { _ in i } } // the system asks for it on a thread of its own
}

enum Painting {
    @MainActor static func image(_ u: Story.Unit, _ k: Int) async -> UIImage? {
        guard let e = try? await Story.episode(u), e.pictures.indices.contains(k), let d = try? await Packs.shared.read("h/\(u.part).webp", e.pictures[k]).data else { return nil }
        return UIImage(data: d)
    }
}
