// Where a text stands on a screenshot: its middle, as parts of the width and height, counted from the top left. usage: find PNG FIRST_LETTERS
import AppKit
import Vision

guard let d = NSData(contentsOfFile: CommandLine.arguments[1]), let im = NSBitmapImageRep(data: d as Data)?.cgImage else { exit(1) }
let q = VNRecognizeTextRequest(); q.recognitionLevel = .accurate; try? VNImageRequestHandler(cgImage: im).perform([q])
for r in q.results ?? [] { if let t = r.topCandidates(1).first?.string, t.hasPrefix(CommandLine.arguments[2]) { print(r.boundingBox.midX, 1 - r.boundingBox.midY); exit(0) } }
