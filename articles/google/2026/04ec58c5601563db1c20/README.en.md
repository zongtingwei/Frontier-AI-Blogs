# Introducing file slicing controls in the Gemini API

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

Google has launched file slicing controls in the Gemini API (Google AI Studio and Gemini platform), along with native file upload support for Microsoft Office and OpenDocument formats. Users can specify PDF page ranges and resolutions, spreadsheet sheets and cell ranges, video time segments and frame rates, and audio time segments, paying tokens only for the parts they need. The feature works with all Gemini 4 models, lets agents specify inspection ranges in function responses, and enables a low-cost browse followed by higher-resolution inspection.

## Practical use

Developers can slice documents, spreadsheets, video, and audio by page, cell, or time segment, reducing local file conversion and rendering work and cutting token costs in multi-turn agent workflows.

## Evidence and limitations

Cited partner-reported results, such as LiteLLM's claim that slicing reduced prompt tokens by 67% and 33%, come from their own test environments. Existing file size and page limits still apply to uploads.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/file-slicing-controls)
