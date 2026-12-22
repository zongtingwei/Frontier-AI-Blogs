---
article_id: 486eae78d3210b80dd6c
source_content_hash: 9353767a16a9098fe59ebd269b73451665d5b40fc26ec544c752c5e14b73c4ee
source_summary_hash: d486b7882b00dd9b5855244f28a976170424d261474356305bb12e02960ab57b
generated_at: '2026-12-22T06:22:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sora can generate videos up to a minute long while maintaining visual
  quality and adherence to the user’s prompt.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T06:23:21+00:00'
  input_hash: 518ef4e13df2b7fec7a38782b6d2d761aa13e6fda37e6365d15cea4f6286b0f7
---

# Creating video from text

OpenAI introduced Sora, a text-to-video model that generates videos up to a minute long, supporting multiple characters, specific motions, and consistent characters and styles across multiple shots within one video; the page shows many example videos generated directly from prompts. Technically, Sora is a diffusion model using a transformer architecture that represents videos as patches akin to GPT tokens, and it adopts DALL·E 3's recaptioning technique; it can also generate video from a static image, extend existing videos, or fill in missing frames. The official page lists limitations: inaccurate physics simulation in complex scenes, poor causal understanding, confusion of spatial details like left and right, people or animals appearing spontaneously in multi-entity scenes, and objects deforming.

## Practical use

Useful as a historical reference or for comparative analysis of Sora's technical approach at the time (diffusion transformer, patch representation, recaptioning), its capabilities, and officially acknowledged weaknesses; the page also describes safety measures such as detection classifiers and C2PA metadata.

## Evidence and limitations

As of April 26, 2026, the Sora product is no longer available, and the page describes a past state; the example videos are officially provided and not independently evaluated, and the page is a product introduction without quantitative performance data.

[Source](https://openai.com/index/sora)
