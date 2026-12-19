---
article_id: 99e102be9e17c77773d2
source_content_hash: e22b4aee24a1507b35e58db911ff008c6856580f2d3205b6d8d4571ade5e25ad
source_summary_hash: acf28b69a184d713673e4efb1bfe1ab77b0c763965ff76dc2a5003b338c4b7aa
generated_at: '2026-12-19T06:35:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we randomly vary colors, textures, lighting conditions, and camera
  settings
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:00+00:00'
  input_hash: 0a2413168f70f77fb25fe69c6b7025bd1e20e431632c4c441983176a0324b88f
---

# Spam detection in the physical world

OpenAI's blog describes a Spam-can detection system trained entirely in simulation and deployed on a physical robotic arm. Using domain randomization—randomly varying colors, textures, lighting, and camera settings in simulation—the team generated diverse enough data for a VGG16-based neural network to predict the exact 3D position of Spam cans in real images. In the real environment, the network can detect Spam cans placed randomly among unseen distractor objects.

## Practical use

Shows a concrete method for sim-to-real transfer via domain randomization in cluttered scenes, directly useful as a reproducible reference for readers training robot perception systems on simulated data.

## Evidence and limitations

The task covers only a single object (the YCB dataset Spam model), so scope is narrow; the blog reports no quantitative detection accuracy or success-rate figures, and extending to detecting phishing is only listed as future work with no results.

[Source](https://openai.com/index/spam-detection-in-the-physical-world)
