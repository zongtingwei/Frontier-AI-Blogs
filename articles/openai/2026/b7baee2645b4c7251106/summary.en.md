---
article_id: b7baee2645b4c7251106
source_content_hash: 768d31acf167611bcb468db6848b6bab156a0d5cfd4c20f6f10bcd84369e032e
source_summary_hash: 11d39197bb515d75a14bce8cbd32a2374fb73ccb0bd2f5668a644870f84fd23f
generated_at: '2026-12-15T03:54:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Astra sent me a link to the playable workshop 28 minutes after my first
  prompt
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:55:30+00:00'
  input_hash: 78b52783b80cce753a88c68be19111bb9096b3e314680feb68f8707061c13878
---

# Building a photorealistic browser game with GPT-6.3 Astra

The author had GPT-6.3 Astra implement global illumination from first principles to build Afterlight, a walkable browser game set in an abandoned swimming pool. Astra used Three.js with WebGL rendering, wrote a C++ path tracer to precompute lighting (averaging 768 samples per lightmap pixel with up to 5 bounces for the original pool), and wrote GLSL shaders for puddle reflections and a flashlight single-bounce approximation. The first playable scene was delivered in 28 minutes under Persistent mode, with the author iterating on fixes such as z-fighting via screenshot feedback.

## Practical use

Demonstrates a workflow of driving a model to write a full rendering engine via natural-language prompts in Codex Persistent mode, including hybrid solutions for light baking, reflection probes, and planar reflections; it provides directly adaptable starting prompts and a debugging method using screenshots to locate bugs.

## Evidence and limitations

The blog is the author's personal experience published on the official developer site; efficiency figures (28 minutes, 41-minute baking) come from the author's conversation logs and are self-reported results. The scene uses static sunlight design, requiring re-baking to change sun angle or walls; game appearance varies by hardware and browser, and images in the article are standard dynamic range.

[Source](https://developers.openai.com/blog/building-afterlight-with-astra)
