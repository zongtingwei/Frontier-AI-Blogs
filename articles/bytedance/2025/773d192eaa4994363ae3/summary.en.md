---
article_id: 773d192eaa4994363ae3
source_content_hash: 19562d47957f44f4a1f6684a2eae016a93ddca5b4f1b96e32585c9fcb4efe8be
source_summary_hash: 2319b631aae5f7e3944a7925898c0e456a3723803cce1632bcdf97395e8cac4f
generated_at: '2026-11-16T15:49:52+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'achieving the state-of-the-art performance on 38 out

  of 60 public benchmarks'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: 264d26da7cb0fdc9e92b5369f94ca88e99531b775c76e79d854271d3c55c545d
---

# Seed1.5-VL Technical Report: ByteDance's Vision-Language Foundation Model

ByteDance's Seed team introduces Seed1.5-VL, composed of a 532M-parameter Seed-ViT vision encoder, an MLP adapter, and a 20B-activation-parameter MoE language model. Pretraining ran on ~3 trillion multimodal tokens in three stages (frozen backbone training of the MLP adapter, full-parameter training, then sequence-length extension to 131,072), with large-scale data synthesis pipelines for OCR, grounding, counting, 3D spatial understanding, video, and GUI; post-training combined SFT with mixed RLHF and RLVR via four rounds of rejection sampling. The model reportedly achieves SOTA on 38 of 60 public benchmarks (DocVQA 96.9, MathVista 85.6 in thinking mode, MMMU 77.9), outperforms OpenAI CUA and Claude 3.7 Sonnet on GUI agent tasks (ScreenSpot-Pro 60.9, OSWorld 36.7%) and 14 Poki games, and shows power-law scaling of OCR/grounding subcategory training losses; pretraining cost ~1.3M H800 GPU hours, and the model was available via the Volcano Engine API.

## Practical use

Offers a reusable reference for building multimodal models: the three-stage pretraining scheme with native-resolution vision encoding, dynamic frame-resolution video sampling with timestamp tokens, data rebalancing for rare visual concepts, the mixed RLHF/RLVR recipe, and hybrid parallelism and load-balancing infrastructure for asymmetric encoder-LLM architectures—useful for designing VLM data pipelines and evaluation frameworks.

## Evidence and limitations

Results are self-reported; some competitor scores were collected via API or cited from public reports in April 2025, and internal benchmarks include proprietary data, so independent verification is not possible. The model still has notable failure cases in fine-grained counting, 3D spatial imagination, combinatorial search reasoning, and hallucination suppression (which the report honestly lists), and scaling extrapolations and metric predictions hold only within a local range.

[Source](https://arxiv.org/pdf/2505.07062)
