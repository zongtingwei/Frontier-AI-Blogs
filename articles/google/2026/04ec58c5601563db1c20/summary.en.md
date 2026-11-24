---
article_id: 04ec58c5601563db1c20
source_content_hash: 91f34eee1ab1629c2b023e185ac06a20598980dd3689169b3d4159bf59dac213
source_summary_hash: 321533e7ccf343d3e8d9058c551e08b213e184def6ee2923feb93d8a22000d9f
generated_at: '2026-11-24T06:04:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: pass PDFs, Office files (docs, slides, spreadsheets), audio, and video
  directly to the Gemini API
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:05:41+00:00'
  input_hash: 4258ea38464766a7fbf2468b2770791e702517fd6aa5efb3ffb6221d4c0b27d2
---

# Introducing file slicing controls in the Gemini API

Google has launched file slicing controls in the Gemini API (Google AI Studio and Gemini platform), along with native file upload support for Microsoft Office and OpenDocument formats. Users can specify PDF page ranges and resolutions, spreadsheet sheets and cell ranges, video time segments and frame rates, and audio time segments, paying tokens only for the parts they need. The feature works with all Gemini 4 models, lets agents specify inspection ranges in function responses, and enables a low-cost browse followed by higher-resolution inspection.

## Practical use

Developers can slice documents, spreadsheets, video, and audio by page, cell, or time segment, reducing local file conversion and rendering work and cutting token costs in multi-turn agent workflows.

## Evidence and limitations

Cited partner-reported results, such as LiteLLM's claim that slicing reduced prompt tokens by 67% and 33%, come from their own test environments. Existing file size and page limits still apply to uploads.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls)
