# How we built OWL, the new architecture behind our ChatGPT-based browser, Atlas

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-30

OpenAI describes OWL (OpenAI's Web Layer), the custom architecture layer for its ChatGPT Atlas browser. Chromium's browser process runs outside the main app as a separate OWL Host, with the Atlas app as an OWL Client communicating over Chromium's Mojo IPC via newly written Swift and TypeScript bindings; web pixels are embedded across processes into NSView through a shared compositing container, input events are converted to WebInputEvents and unhandled ones re-synthesized as NSEvents, and the UI was fully rewritten in SwiftUI, AppKit, and Metal with Chromium distributed as a prebuilt binary so most engineers avoid local builds. In Agent mode, popup elements are composited back into a full-screen image for the computer-use model, agent-generated events route directly to the renderer to preserve sandbox boundaries, and agent sessions can launch isolated in-memory storage via StoragePartition, discarding all cookies and site data afterwards.

## Practical use

Offers concrete techniques for decoupling a browser engine from the application process—IPC bindings, cross-process render compositing, input event forwarding, and Agent-mode compositing and storage isolation—useful as a reference for similar layered architectures and sandboxing designs.

## Evidence and limitations

Based on OpenAI's official engineering description of the macOS Atlas/OWL implementation and involves macOS private APIs (e.g., CALayerHost); it reflects the design at time of writing, with no independent performance or behavior benchmarks included.

[Source](https://openai.com/index/building-chatgpt-atlas)
