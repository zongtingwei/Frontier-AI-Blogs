---
article_id: a2cadac0f94d0864a5cd
source_content_hash: 73c42499f9b7fd359cd67d15b5bf680180e135f9425ca1fffa5793d26f16dc03
source_summary_hash: abfb7a62b3888070549ebdae8cc1c52936767073f45c8fa60c5a345901fa5b36
generated_at: '2026-11-16T15:58:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: For now, we are restricting this capability and working to better understand
  how to safely
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:58:16+00:00'
  input_hash: 63b43f97f404a07d8a45b4743c157f942ac0d6b39639a4e7aefc5d15b278cd82
---

# Gemini Omni Flash Model Card: A Technical Report on a Conversational Video Generation and Editing Model

The report describes Gemini Omni Flash and its Gemini Omni 1.1 Flash version, transformer-based natively multimodal models that accept text, image, audio, and video inputs and output high-resolution video with audio, supporting conversational video editing. Training data span audio, video, images, and text, with video accompanied by captions of varying detail, filtered for compliance, safety, and quality and semantically deduplicated; training used Google TPUs with JAX and ML Pathways. The report states the model follows simple and complex instructions and simulates real-world physics, and is distributed via the Gemini App, YouTube, and Google Flow; safety measures include in-training evaluation, human and automated red-teaming, pre-release ethics and safety review, production filters in post-training, and SynthID digital watermarking of generated content.

## Practical use

Helps developers understand the model's input/output specifications, training and safety evaluation processes, distribution channels, and usage restrictions, for assessing its suitability for video generation and conversational editing and for staying within Google's generative AI prohibited-use policies.

## Evidence and limitations

The report is an official self-description and provides no quantitative benchmark results or comparisons; editing people's voices is currently restricted; known limitations include editing consistency, complex motion scenarios, and precise text rendering; the model card may be revised with future versions.

[Source](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Omni-Flash-Model-Card.pdf)
