# How we built OWL, the new architecture behind our ChatGPT-based browser, Atlas

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-30

The article describes Atlas's OWL architecture: Chromium browser processes are moved to a separate service layer that a SwiftUI/AppKit app communicates with via Mojo, enabling asynchronous startup, UI-failure isolation, and faster development via a precompiled engine. It further explains cross-process compositing and input forwarding, and how agent mode merges popup surfaces, routes events directly into the renderer, and isolates logged-out sessions with a separate memory store.

## Practical use

Offers design guidance on process boundaries, rendering bridges, and input routing for integrating Chromium into native apps, plus a concrete approach to isolating browser agent sessions.

## Evidence and limitations

It is an official architecture description without systematic performance benchmarks or security test results. Implementation details are macOS-focused and use the private CALayerHost API; applicability to other platforms is not addressed.

[Source](https://openai.com/index/building-chatgpt-atlas)
