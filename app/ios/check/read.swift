// Says in words what a screenshot shows: how bright and varied it is, where the turn probe's yellow edge is, and the text on it.
// usage: swift read.swift *.png
import AppKit
import Vision

for path in CommandLine.arguments.dropFirst() {
    guard let d = NSData(contentsOfFile: path), let im = NSBitmapImageRep(data: d as Data)?.cgImage else { continue }
    let w = im.width, h = im.height; var px = [UInt8](repeating: 0, count: w * h * 4)
    let c = CGContext(data: &px, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4, space: CGColorSpace(name: CGColorSpace.sRGB)!, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    c.draw(im, in: CGRect(x: 0, y: 0, width: w, height: h))
    var sum = 0.0, sq = 0.0, n = 0.0, x0 = w, x1 = 0, y0 = h, y1 = 0
    for y in stride(from: 0, to: h, by: 3) { for x in stride(from: 0, to: w, by: 3) {
        let i = (y * w + x) * 4, r = Double(px[i]), g = Double(px[i + 1]), b = Double(px[i + 2]), l = (r + g + b) / 3; sum += l; sq += l * l; n += 1
        if r > 240, g > 200, g < 235, b > 45, b < 100 { x0 = min(x0, x); x1 = max(x1, x); y0 = min(y0, y); y1 = max(y1, y) }
    } }
    var best: [String] = []
    for turn in [CGImagePropertyOrientation.up, .left, .right] { let q = VNRecognizeTextRequest(); q.recognitionLevel = .accurate; try? VNImageRequestHandler(cgImage: im, orientation: turn).perform([q]); let t = (q.results ?? []).compactMap { $0.topCandidates(1).first }.filter { $0.confidence > 0.4 }.map(\.string); if t.joined().count > best.joined().count { best = t } }
    print("SCREEN \((path as NSString).lastPathComponent) \(w)x\(h) mean \(Int(sum / n)) spread \(Int((sq / n - sum * sum / n / n).squareRoot()))", x1 > 0 && path.contains("turn") ? "edge x \(x0)-\(x1) y \(y0)-\(y1)" : "", "| " + best.joined(separator: " / ").prefix(420))
}
