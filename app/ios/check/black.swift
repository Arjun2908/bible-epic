// How bright the middle of the screen was through a screen recording, to find black gaps. usage: swift black.swift *.mov
import AVFoundation

for path in CommandLine.arguments.dropFirst() {
    let a = AVURLAsset(url: URL(fileURLWithPath: path)), name = (path as NSString).lastPathComponent
    guard let t = a.tracks(withMediaType: .video).first, let r = try? AVAssetReader(asset: a) else { print("BLACK \(name) cannot be read"); continue }
    let o = AVAssetReaderTrackOutput(track: t, outputSettings: [kCVPixelBufferPixelFormatTypeKey as String: kCVPixelFormatType_32BGRA]); r.add(o); r.startReading()
    var F: [(Double, Int)] = []
    while let s = o.copyNextSampleBuffer() {
        guard let b = CMSampleBufferGetImageBuffer(s) else { continue }
        CVPixelBufferLockBaseAddress(b, .readOnly); defer { CVPixelBufferUnlockBaseAddress(b, .readOnly) }
        let p = CVPixelBufferGetBaseAddress(b)!.assumingMemoryBound(to: UInt8.self), row = CVPixelBufferGetBytesPerRow(b), w = CVPixelBufferGetWidth(b), h = CVPixelBufferGetHeight(b); var sum = 0, n = 0
        for y in stride(from: h / 3, to: h * 2 / 3, by: 16) { for x in stride(from: w / 3, to: w * 2 / 3, by: 16) { let q = p + y * row + x * 4; sum += (Int(q[0]) + Int(q[1]) + Int(q[2])) / 3; n += 1 } }
        F.append((CMSampleBufferGetPresentationTimeStamp(s).seconds, sum / max(1, n)))
    }
    let end = a.duration.seconds; var dark: [String] = [], from: Double? = nil, line: [String] = [], last = -1.0
    for (i, f) in F.enumerated() {
        if f.1 < 8 { from = from ?? f.0 }
        if let d = from, f.1 >= 8 || i == F.count - 1 { dark.append(String(format: "%.2f-%.2f", d, f.1 >= 8 ? f.0 : end)); from = nil }
        if f.0 - last >= 0.25 { line.append(String(format: "%.1f:%d", f.0, f.1)); last = f.0 }
    }
    print("BLACK \(name) \(F.count) frames in \(String(format: "%.1f", end)) s, darkest \(F.map(\.1).min() ?? -1) of 255, dark stretches: \(dark.isEmpty ? "none" : dark.joined(separator: " "))\n      brightness", line.joined(separator: " "))
}
