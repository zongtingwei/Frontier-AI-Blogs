// Extract text from image-only PDF pages without changing the original bytes.
import Foundation
import PDFKit
import Vision
import AppKit

let input = URL(fileURLWithPath: CommandLine.arguments[1])
guard let pdf = PDFDocument(url: input) else { fatalError("Cannot open PDF") }
let pages = CommandLine.arguments[2].split(separator: ",").compactMap { Int($0) }
var output: [String: String] = [:]
for number in pages {
    try autoreleasepool {
        guard let page = pdf.page(at: number - 1) else { throw NSError(domain: "PDFPage", code: number) }
        let bounds = page.bounds(for: .mediaBox)
        let image = page.thumbnail(of: NSSize(width: bounds.width * 3, height: bounds.height * 3), for: .mediaBox)
        guard let cg = image.cgImage(forProposedRect: nil, context: nil, hints: nil) else { throw NSError(domain: "PDFImage", code: number) }
        let request = VNRecognizeTextRequest()
        request.recognitionLevel = .accurate
        request.recognitionLanguages = ["en-US", "zh-Hans"]
        request.usesLanguageCorrection = false
        try VNImageRequestHandler(cgImage: cg).perform([request])
        output[String(number)] = (request.results ?? []).compactMap { $0.topCandidates(1).first?.string }.joined(separator: "\n")
    }
}
let data = try JSONSerialization.data(withJSONObject: output, options: [.sortedKeys])
FileHandle.standardOutput.write(data)
