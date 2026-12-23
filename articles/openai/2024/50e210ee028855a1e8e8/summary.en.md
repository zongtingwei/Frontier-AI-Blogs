---
article_id: 50e210ee028855a1e8e8
source_content_hash: ff0228a49077ce8f99ffed6429f1dcc34b77680b5b871a39e23854e037749d43
source_summary_hash: 93782933a1a97b051d9bc49929dfb05f444e071f71c3e89a4012cd25b4a6a4cb
generated_at: '2026-12-23T01:40:50+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It correctly identified ~98% of DALL·E 3 images and less than ~0.5%
  of non-AI generated images were incorrectly tagged as being from DALL·E 3.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:41:44+00:00'
  input_hash: cf7cccc349bd7101deb0f7e259b1f8f1f696da04ba2eedd7883b921814199999
---

# Understanding the source of what we see and hear online

OpenAI announced two content provenance initiatives: joining the C2PA (Coalition for Content Provenance and Authenticity) steering committee, and opening applications for researchers to test its DALL·E 3 image detection classifier. Since 2024, images generated and edited via DALL·E 3 in ChatGPT and the API carry C2PA metadata, with credentials updated to reflect edits. Internal testing showed the classifier correctly identified about 98% of DALL·E 3 images, with roughly 0.5% of non-AI images mislabeled; common modifications like compression and cropping had little effect, but performance was lower on images from other AI models, mislabeling about 5–10%. The blog also noted text watermarks are easily bypassed by global alterations like translation or paraphrasing and may stigmatize non-native English speakers, that metadata with cryptographic signatures is more promising due to no false positives, that Voice Engine includes audio watermarking, and that OpenAI and Microsoft set up a $2 million societal resilience fund.

## Practical use

Provides concrete accuracy figures and limitations for an AI image detection classifier, useful for assessing the real-world effectiveness of AI-generated content detection tools; the C2PA metadata edit-tracking mechanism serves as a reference approach for verifying digital content provenance.

## Evidence and limitations

The accuracy figures come from OpenAI's internal testing of an early version and are not independently verified; the classifier performs poorly on images from other AI models. Watermarking and metadata remain research-stage approaches—users can strip information or create misleading content without provenance, and Voice Engine with its audio watermark was at that time only in limited research preview.

[Source](https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online)
