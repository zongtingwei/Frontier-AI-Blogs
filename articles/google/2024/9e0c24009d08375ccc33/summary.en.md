---
article_id: 9e0c24009d08375ccc33
source_content_hash: f516e21cd909c6b7629e68cdf57f9e213adbaf13b276b89abd708ee6d951a409
source_summary_hash: edfa24c6e5dc6e3d7ce2375aaea195053d15749c5231b40ebc233ac9df43684d
generated_at: '2026-11-16T11:06:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Genie 2 can generate consistent worlds for up to a minute, with the
  majority of examples shown lasting
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  input_hash: 425b365de5618bf9dce30cf43ddf9547768af9ff2a19ea92df3858f73d7f00a6
---

# Genie 2: A Large-Scale Foundation World Model

The blog introduces Genie 2, an autoregressive latent diffusion world model trained on a large video dataset that can generate playable, action-controllable 3D environments from a single image prompt (e.g., an Imagen 3 image or a real photo), played via keyboard and mouse. The model shows emergent capabilities including action control, counterfactual trajectory generation, long-horizon memory of off-screen content, object interactions, character animation, NPC modeling, physics and lighting effects, maintaining consistent worlds for up to a minute, with most examples lasting 10-20 seconds. It also enables rapid prototyping of environments and evaluation of the SIMA agent on unseen generated worlds.

## Practical use

Understand the technical architecture of foundation world models (autoencoder, causally masked transformer dynamics model, classifier-free guidance), Genie 2's capabilities and constraints (consistency duration, quality-vs-realtime tradeoff), and how to use it for generating training/evaluation environments and testing agents like SIMA.

## Evidence and limitations

The research is early-stage, with the blog acknowledging substantial room for improvement in both agent and environment generation; most examples maintain consistency for only 10-20 seconds; the distilled real-time version has reduced quality; the demos are qualitative without systematic benchmark numbers.

[Source](https://deepmind.google/blog/genie-2-a-large-scale-foundation-world-model)
