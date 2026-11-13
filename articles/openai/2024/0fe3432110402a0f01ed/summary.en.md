---
article_id: 0fe3432110402a0f01ed
source_content_hash: 584b78cbcc44f4d4b12eb5bb5c1a2ab24a4765eb569c8b1fd4467c8f1b227fb5
source_summary_hash: e12bd86ffde86535e58210e82d8daf7396595fbf0998d5a28eaf397de2d2f3f2
generated_at: '2026-11-13T10:56:30+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We leverage a transformer architecture that operates on spacetime patches
  of video and image latent codes.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 0a7a53a07d58b1cecd2758708d70213e91269af1465da9b2c56960a3e0064227
---

# Video generation models as world simulators

This technical report introduces Sora, which unifies images and videos using spacetime latent patches and trains a diffusion Transformer jointly on data of varying durations, resolutions, and aspect ratios; OpenAI reports it can generate high-definition videos up to one minute long. The article shows text-, image-, and video-conditioned generation and editing, plus partial 3D consistency, object permanence, and simulated digital worlds. The authors propose that scaling video models may lead toward general-purpose simulators, while acknowledging clear deficiencies in basic physics, state changes, and long-video consistency.

## Practical use

Provides a technical overview of unified representations, variable-size training, and scaling behavior in video generation, and suggests directions for world-model research worth further validation.

## Evidence and limitations

The report relies mainly on qualitative examples and does not release full model or implementation details; visual coherence or partial simulation phenomena do not imply reliable mastery of physics, and the general-simulator claim remains a research hypothesis.

[Source](https://openai.com/index/video-generation-models-as-world-simulators)
