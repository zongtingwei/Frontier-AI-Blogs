---
article_id: 3597456ad63916f84e80
source_content_hash: e9ded1ca6e685ad14651a5116e896bc0f879a589afc2efcfaf65feaa59db2688
source_summary_hash: a9d99f14633ab2e877524a4c1a5bc12d26c5d4b17ca396a2cfe5984765984a5d
generated_at: '2026-11-16T11:21:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Extract uses this mapping to convert the extracted polygon shape from
  pixels to precise geographical coordinates
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:18+00:00'
  input_hash: 778ea8b447deb745eb63448b4ab9dd19997af2fdfaa250707bedb75ff8464e2f
---

# UK's Extract uses Gemini to turn planning documents into structured geographic data

The blog describes Extract, built by the UK Government's i.AI team using Gemini through Vertex AI to convert text, handwritten annotations and blurry maps in planning documents into structured data. The system combines tools such as OpenCV and Segment Anything to extract boundaries, then uses Ordnance Survey maps and LoFTR matching for georeferencing, converting pixels into geographic coordinates. The UK Government reported that document conversion could fall from up to two hours manually to 40 seconds; at the time, Extract was being tested at four councils, with availability to all councils planned for spring 2026.

## Practical use

The system offers a reference workflow for combining multimodal models and vision tools to digitize historical maps and administrative records, particularly the connection between boundary extraction, map registration and geographic coordinate conversion.

## Evidence and limitations

The 40-second figure is a government-reported document conversion time, not the duration of a complete planning approval process, and the blog provides no accuracy figures or independent evaluation. Nationwide availability was a plan at the time; the healthcare, education and policing benefit figures cited at the end are separate projections of potential benefits, not measured outcomes from Extract.

[Source](https://blog.google/innovation-and-ai/products/uk-government-harnesses-gemini-to-support-faster-planning-decisions)
