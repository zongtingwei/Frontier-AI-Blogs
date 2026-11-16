# UK's Extract uses Gemini to turn planning documents into structured geographic data

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-09

The blog describes Extract, built by the UK Government's i.AI team using Gemini through Vertex AI to convert text, handwritten annotations and blurry maps in planning documents into structured data. The system combines tools such as OpenCV and Segment Anything to extract boundaries, then uses Ordnance Survey maps and LoFTR matching for georeferencing, converting pixels into geographic coordinates. The UK Government reported that document conversion could fall from up to two hours manually to 40 seconds; at the time, Extract was being tested at four councils, with availability to all councils planned for spring 2026.

## Practical use

The system offers a reference workflow for combining multimodal models and vision tools to digitize historical maps and administrative records, particularly the connection between boundary extraction, map registration and geographic coordinate conversion.

## Evidence and limitations

The 40-second figure is a government-reported document conversion time, not the duration of a complete planning approval process, and the blog provides no accuracy figures or independent evaluation. Nationwide availability was a plan at the time; the healthcare, education and policing benefit figures cited at the end are separate projections of potential benefits, not measured outcomes from Extract.

[Source](https://blog.google/innovation-and-ai/products/uk-government-harnesses-gemini-to-support-faster-planning-decisions)
