# Shot2Story: A New Benchmark for Comprehensive Understanding of Multi-Shot Videos

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/deb13689a1f113a3d365a7fea08861051e6470d5cd7320574c1cdac75e196acd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-05

This ICLR 2025 paper introduces Shot2Story, a benchmark of 42,958 multi-shot short videos (10-40 seconds, averaging 4.4 shots) drawn from HD-VILA-100M, segmented with TransNetV2 and filtered by CLIP similarity and static content. Each shot has human-annotated visual and narration descriptions (over 80% of visual descriptions human-corrected), and GPT-4 generates ~218.3-word video-level summaries from shot descriptions, with over 40% human-corrected. Three QA categories (temporal, multi-shot holistic, audio) yield 4,905 validation and 6,465 test QA pairs; baselines built on frozen visual encoders plus LLMs (MiniGPT-4, VideoChat2 variants) show ASR text is key for audiovisual understanding and shot-structured input outperforms whole-video processing, with VideoChat2-SUM-shot scoring 40.5 on Shot2Story-QA versus ~14 for video VLMs like Video-LLaVA. The generated summaries also enable zero-shot text-based video QA, matching several instruction-tuned models on MSRVTT-QA and ActivityNet-QA.

## Practical use

Useful for multi-shot video understanding, audiovisual modeling, and video summarization research: it provides human-verified shot-level dual-channel annotations (visual + narration), long summaries, and category-specific QA; the summary-to-text-QA zero-shot approach offers evaluation without video instruction tuning; and findings on ASR importance and shot-structured input can guide video LLM input design.

## Evidence and limitations

Videos come mainly from HD-VILA-100M, skewed toward human activity and visually related audio; summaries are LLM-generated with human correction and may omit details and favor salient events, and the 90K supplementary summary training data are unverified. Summary quality metrics (CIDEr only 8.6-9.0) indicate substantial remaining errors, QA accuracy is affected by summary hallucination, and conclusions are limited to the dataset's scenarios and durations.

[Source](https://arxiv.org/pdf/2312.10300)
