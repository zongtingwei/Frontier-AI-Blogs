---
article_id: 99e102be9e17c77773d2
source_content_hash: 386088b84a9b24241a39ccce8445ddfad25b6ed966f97a8a239d41827881f8ed
source_summary_hash: 9d513ffbf34eeed64036e6a87607e7cd790d17eb778d68691fbc5e83687b3151
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we randomly vary colors, textures, lighting conditions, and camera
  settings in simulated scenes.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:10+00:00'
  input_hash: 3737b35418784319b066bc1b9a11c3c7fc38a6d8e0bb68dd0a2613e5e2c24467
---

# Spam Detection in the Physical World

Using detection of physical Spam lunch meat cans as an example, the article describes training a vision model solely on simulated images and deploying it on a real robot. By randomly varying scene colors, textures, lighting, and camera settings, a VGG16-based network learns to predict the cans' 3D positions. The authors report the model detects targets in real images even with distractors, randomly placed and unseen during training, in the surroundings.

## Practical use

A domain randomization case for building robot vision training data cheaply, showing how simulated scene diversity can support object localization in cluttered real scenes.

## Evidence and limitations

Spam here refers to physical cans, not email spam detection results. The article provides no localization errors, success rates, or validation across broad object categories.

[Source](https://openai.com/index/spam-detection-in-the-physical-world)
