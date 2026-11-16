---
article_id: 6ea4b2dafda1ebb5087f
source_content_hash: a84653bb7c2651d0453e7afadac2e588c0585c89e2d98c26b8a4d0d9583a47c2
source_summary_hash: 643e5225701c36b845620bfa43d5794be7669cb8751569c1a67cd591ce4cf28a
generated_at: '2026-11-16T11:08:06+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: analyze up to 10 seconds of prior context
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:08:06+00:00'
  input_hash: eed2bcf9cbee431616ba2803e19cee40e65184bb7b7fd7cd4f7c3b55a0210923
---

# Gemini Omni 1.1 Flash Released: Scene Extension, First/Last Frame Control, and 4K Output

The blog introduces new controls for the Gemini Omni 1.1 Flash generative video model: scene extension analyzes up to 10 seconds of prior context (previous models referenced only the final second), extending in 10-second increments up to 40 seconds cumulative; first and last frames can be specified to generate transitions; 360p draft generation is up to 60% faster at about a third of the cost versus standard 720p (official throughput comparison); outputs reach 1080p/4K; multimodal input can reference up to three seconds of video for character consistency. Customers Adobe, Figma Weave, GMI Cloud, and Runway use the model via the Agent Platform API.

## Practical use

Developers can design long-narrative video workflows: draft cheaply in 360p, then use first/last frame control and 4K upscaling for final output; official docs and cookbook provide integration examples.

## Evidence and limitations

Speed and cost figures use the official throughput comparison; customer quotes are vendor self-reports; pricing follows the blog's table and availability evolves with rollout.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-omni-1-1-flash)
