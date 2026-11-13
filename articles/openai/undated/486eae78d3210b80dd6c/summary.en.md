---
article_id: 486eae78d3210b80dd6c
source_content_hash: d50152380aefcda61bc4454eb3e20737efa24e9fb0c81a3b9cf870e46266019a
source_summary_hash: 05fd2c240a3d5aee30ebe90b1a4425caaf021bde34e6c67afb7ed1a1a65b335d
generated_at: '2026-11-13T10:53:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sora can generate videos up to a minute long while maintaining visual
  quality
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:55+00:00'
  input_hash: 24dac46506fd76b228e76f4101aea2e9334c84eab5c25e835d922a9dabd0abee
---

# Creating video from text

The article introduces the then-current Sora text-to-video model, which generates videos up to a minute long and can animate still images, extend videos, or fill in missing frames. It uses a diffusion and Transformer architecture with unified patch-based representation of images and videos and detailed training captions for better instruction following; the page also shows failure cases in physical interaction, causality, and spatial detail. The article covers safety work including red-teaming and content detection, and notes the Sora product will no longer be available from April 26, 2026.

## Practical use

Useful for understanding basic technical approaches to video generation and, using the failure cases, designing checks for physical consistency, subject persistence, and prompt adherence.

## Evidence and limitations

The showcased samples and official capability descriptions are not a systematic performance evaluation; real-world simulation is a research direction and does not imply reliable grasp of physics, and some safety measures remain planned deployment steps in the text.

[Source](https://openai.com/index/sora)
