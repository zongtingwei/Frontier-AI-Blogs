---
article_id: fb5151ed26aacda66e97
source_content_hash: 80c4b84bf854bef647eced70b512f36094b9c8e2c3f7f1f14e0f1bf7b6e9a125
source_summary_hash: c74f8a936c4db3e4cb47c838ac23b8e8b3ba1cf42a7e002ba9b513bb3a89b706
generated_at: '2026-12-16T04:24:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "Shot2Story with detailed shot-level captions,\n                  \
  \                                   comprehensive video summaries and question-answering\
  \ pairs"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:00+00:00'
  input_hash: e93fe8c7f78eb80bc23ef4eeb7d6bea97b07d60e65510fb7888bf53234c1eadf
---

# Shot2Story: A New Benchmark for Comprehensive Understanding of Multi-Shot Videos

This ICLR 2025 paper introduces Shot2Story, a benchmark of 42,958 multi-shot short videos (10-40 seconds, averaging 4.4 shots) drawn from HD-VILA-100M, segmented with TransNetV2 and filtered by CLIP similarity and static content. Each shot has human-annotated visual and narration descriptions (over 80% of visual descriptions human-corrected), and GPT-4 generates ~218.3-word video-level summaries from shot descriptions, with over 40% human-corrected. Three QA categories (temporal, multi-shot holistic, audio) yield 4,905 validation and 6,465 test QA pairs; baselines built on frozen visual encoders plus LLMs (MiniGPT-4, VideoChat2 variants) show ASR text is key for audiovisual understanding and shot-structured input outperforms whole-video processing, with VideoChat2-SUM-shot scoring 40.5 on Shot2Story-QA versus ~14 for video VLMs like Video-LLaVA. The generated summaries also enable zero-shot text-based video QA, matching several instruction-tuned models on MSRVTT-QA and ActivityNet-QA.

## Practical use

Useful for multi-shot video understanding, audiovisual modeling, and video summarization research: it provides human-verified shot-level dual-channel annotations (visual + narration), long summaries, and category-specific QA; the summary-to-text-QA zero-shot approach offers evaluation without video instruction tuning; and findings on ASR importance and shot-structured input can guide video LLM input design.

## Evidence and limitations

Videos come mainly from HD-VILA-100M, skewed toward human activity and visually related audio; summaries are LLM-generated with human correction and may omit details and favor salient events, and the 90K supplementary summary training data are unverified. Summary quality metrics (CIDEr only 8.6-9.0) indicate substantial remaining errors, QA accuracy is affected by summary hallucination, and conclusions are limited to the dataset's scenarios and durations.

[Source](https://arxiv.org/pdf/2312.10300)
