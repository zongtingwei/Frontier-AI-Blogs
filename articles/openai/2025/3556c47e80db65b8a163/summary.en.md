---
article_id: 3556c47e80db65b8a163
source_content_hash: 498a22dc6f057d6c99ecf5678c40dd21b0f7021e8ed5902ba906f94259496e8c
source_summary_hash: fb76c403fd6c9f78a8d861bfc2dac69e2ffd8aa1c1751d30bbdcdae9bf72643a
generated_at: '2026-11-13T10:49:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’re taking that idea further by moving Chromium itself out of the
  main application process
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:55+00:00'
  input_hash: 1ca6fe9a9129c102347d27140f6fb54649ad7379bf2a6629ff5bba5d01f5703f
---

# How we built OWL, the new architecture behind our ChatGPT-based browser, Atlas

The article describes Atlas's OWL architecture: Chromium browser processes are moved to a separate service layer that a SwiftUI/AppKit app communicates with via Mojo, enabling asynchronous startup, UI-failure isolation, and faster development via a precompiled engine. It further explains cross-process compositing and input forwarding, and how agent mode merges popup surfaces, routes events directly into the renderer, and isolates logged-out sessions with a separate memory store.

## Practical use

Offers design guidance on process boundaries, rendering bridges, and input routing for integrating Chromium into native apps, plus a concrete approach to isolating browser agent sessions.

## Evidence and limitations

It is an official architecture description without systematic performance benchmarks or security test results. Implementation details are macOS-focused and use the private CALayerHost API; applicability to other platforms is not addressed.

[Source](https://openai.com/index/building-chatgpt-atlas)
