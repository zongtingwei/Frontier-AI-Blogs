---
article_id: 10c49621256034fe046c
source_content_hash: a7f115489922ad5f1a2aa0088541ff592f50a18e17655ca3a74642ce25ee9715
source_summary_hash: 101c629d0fe4df25c803cc760da0f497dd571719dac993ae2bba3c15fc225bd8
generated_at: '2026-12-01T04:38:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: it adds support for video references, flexible multi-track separation,
  and up to six minutes
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-01T04:39:33+00:00'
  input_hash: 834a8aac739b1f5e0140ea99a0d5467719b003b2f8e95ad523ea708d20d4ee43
---

# ByteDance Releases Seed Audio 1.5: Audio Generation for Professional Production

ByteDance's official blog introduces three upgrades to the Seed Audio 1.5 audio generation model: it supports combining text, audio, and video references to generate complete soundtracks and offers video dubbing in over 30 languages; it can separate vocals, sound effects, and ambience into independent tracks, further split by speaker or sound category; and the maximum single-generation length extends from two to six minutes, with timestamp control extended to music, sound effects, and ambience. Official subjective evaluations show it outperforms comparison models on dubbing and vocal separation tasks, with speech separation availability above 96%.

## Practical use

Readers can learn the model's specific capabilities and evaluation data for video soundtracking, multi-track separation, and long-form audio generation, useful for assessing its fit in professional audio post-production workflows such as film, advertising, and audiobooks.

## Evidence and limitations

All evaluation results are ByteDance's own subjective assessments, with no sample sizes or protocols disclosed; the company itself acknowledges partial instruction non-compliance in long complex generations, weak prosody in low-resource languages, residual leakage in separated tracks, and the need to improve complex timestamp adherence. The model was live on platforms like Dreamina, and performance claims rest on official reports.

[Source](https://seed.bytedance.com/en/blog/introducing-seed-audio-1-5-audio-creation-for-professional-production)
