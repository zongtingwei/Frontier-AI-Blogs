---
article_id: 3556c47e80db65b8a163
source_content_hash: 90ba102815142ba913438f3cee0251723086dae80a118f8f0a7bd5d5db0c550b
source_summary_hash: 2da94d66d62739049dad1653f8c380d42ef38586854b16b20fc68d5c423d6a92
generated_at: '2026-12-18T01:58:46+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: running Chromium’s browser process outside of the main Atlas app process
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:00:33+00:00'
  input_hash: 2530d8f3257fe0a1c6fea14665d5bf4cd728d7d54ad6a330a7d8966fa70be614
---

# How we built OWL, the new architecture behind our ChatGPT-based browser, Atlas

OpenAI describes OWL (OpenAI's Web Layer), the custom architecture layer for its ChatGPT Atlas browser. Chromium's browser process runs outside the main app as a separate OWL Host, with the Atlas app as an OWL Client communicating over Chromium's Mojo IPC via newly written Swift and TypeScript bindings; web pixels are embedded across processes into NSView through a shared compositing container, input events are converted to WebInputEvents and unhandled ones re-synthesized as NSEvents, and the UI was fully rewritten in SwiftUI, AppKit, and Metal with Chromium distributed as a prebuilt binary so most engineers avoid local builds. In Agent mode, popup elements are composited back into a full-screen image for the computer-use model, agent-generated events route directly to the renderer to preserve sandbox boundaries, and agent sessions can launch isolated in-memory storage via StoragePartition, discarding all cookies and site data afterwards.

## Practical use

Offers concrete techniques for decoupling a browser engine from the application process—IPC bindings, cross-process render compositing, input event forwarding, and Agent-mode compositing and storage isolation—useful as a reference for similar layered architectures and sandboxing designs.

## Evidence and limitations

Based on OpenAI's official engineering description of the macOS Atlas/OWL implementation and involves macOS private APIs (e.g., CALayerHost); it reflects the design at time of writing, with no independent performance or behavior benchmarks included.

[Source](https://openai.com/index/building-chatgpt-atlas)
