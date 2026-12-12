---
article_id: 7a171ab94f95cbf96657
source_content_hash: 9f5a8e6cca580cbfe7edcfd2a86fbaebcd0b9a7138f52377dd290826d1da8c81
source_summary_hash: 612210642686993e85e3cb1944e21bdf447c6f3d0b8ed0b17b919311f72e8afb
generated_at: '2026-12-11T03:20:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we introduce windowed attention in most layers, which ensures that
  computational cost scales
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:21:18+00:00'
  input_hash: c7ed98473ecab19d879219f16e6ff1586eac7da7638fbb4a4ca0b60d352cf01e
---

# Qwen2.5-VL Technical Report

The report introduces the Qwen2.5-VL family of vision-language models (3B, 7B, 72B), built from a redesigned ViT vision encoder, an MLP vision-language merger, and the Qwen2.5 LLM. Key techniques include windowed attention in the vision encoder (full attention in only four layers, windows up to 112×112) to cut compute while supporting native dynamic resolution; aligning MRoPE's temporal dimension with absolute time plus dynamic FPS sampling for long-video understanding and second-level event grounding; and representing bounding-box coordinates using the input image's actual dimensions to support box/point grounding and counting. Pretraining data grew from 1.2 trillion to about 4.1 trillion tokens across three stages (ViT alignment, multimodal pretraining, long-context pretraining with sequence lengths 8192 to 32768), followed by SFT (about 2 million examples, half text and half multimodal) plus DPO, with domain classification filtering, reward-model-based selection, and rejection sampling to improve reasoning data. Reported benchmark results for the 72B model include MMMU 70.2, MathVista 74.8, DocVQA 96.4, OCRBench_v2 61.5 English / 63.7 Chinese, Charades-STA video grounding mIoU 50.9, GUI agent scores of ScreenSpot 87.1% and ScreenSpot Pro 43.6% accuracy, and 35% success on AndroidWorld without auxiliary markup; the team states the 72B is comparable to GPT-4o and Claude 3.5 Sonnet on document and chart understanding.

## Practical use

Useful for understanding open-source VLM implementation details: the rationale for native dynamic resolution and absolute-time encoding, how windowed attention lowers vision-encoder compute, the QwenVL HTML format for document parsing, the three-stage pretraining and SFT/DPO pipeline, and concrete SFT filtering and rejection-sampling practices; the detailed per-benchmark scores enable horizontal comparison with similar models.

## Evidence and limitations

All results are benchmark scores self-reported by Alibaba's Qwen team, with comparison model versions and timing per the report; evaluation capped videos at 768 frames and 24576 video tokens, and online agent evaluation depended on specific platform environments. No third-party replication is provided, so capability claims are official results rather than independent evaluations.

[Source](https://arxiv.org/pdf/2502.13923)
