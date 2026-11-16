---
article_id: 733f9acca91279db264a
source_content_hash: 360196912d3a102c32ad1c066b00303d1c7ce9649cc5ea782e479f1d312c8c90
source_summary_hash: f89ff2d99074e8b99dfbbb7b264832a96e8009eb8c67dfc2d571defc4c305b9b
generated_at: '2026-11-16T13:02:09+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Qwen2-VL can understand videos over 20 minutes for high-quality video-based
  question answering
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:09+00:00'
  input_hash: 5760d9590771d696609624b373f6a71a43a468eb228a66129e4b8cd9ff845a36
---

# Qwen2-VL: Enhanced Image, Video, and Visual-Agent Capabilities

The blog introduces Qwen2-VL based on Qwen2, open-sourcing the 2B and 7B models under Apache 2.0 and providing a 72B API. The model supports images at varied resolutions, multiple images, videos longer than 20 minutes, multilingual text in images, and visual-agent interactions with function calling. Its architecture adds Naive Dynamic Resolution and M-ROPE, and the blog reports strong results on visual, document, video, and agent benchmarks with examples for Transformers, vLLM, and the API.

## Practical use

It can support image and video question answering, document and table understanding, chart analysis, visual code-problem solving, and visual interactions connected to external tools.

## Evidence and limitations

The blog states that the model cannot extract audio from videos and that its knowledge is current only through June 2023. It does not guarantee complete accuracy on complex instructions or scenarios and is relatively weak at counting, character recognition, and 3D spatial awareness. The 72B version is provided through an API, while 2B and 7B are open-source models with different access and licensing arrangements.

[Source](https://qwenlm.github.io/blog/qwen2-vl)
