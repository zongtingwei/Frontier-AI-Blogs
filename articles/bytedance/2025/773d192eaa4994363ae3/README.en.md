# Seed1.5-VL Technical Report: ByteDance's Vision-Language Foundation Model

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/31f4a473f3653102aa2db5c13c9cfad6e667fe0a5440d2916a02e086b9f1d5e4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-13

ByteDance's Seed team introduces Seed1.5-VL, composed of a 532M-parameter Seed-ViT vision encoder, an MLP adapter, and a 20B-activation-parameter MoE language model. Pretraining ran on ~3 trillion multimodal tokens in three stages (frozen backbone training of the MLP adapter, full-parameter training, then sequence-length extension to 131,072), with large-scale data synthesis pipelines for OCR, grounding, counting, 3D spatial understanding, video, and GUI; post-training combined SFT with mixed RLHF and RLVR via four rounds of rejection sampling. The model reportedly achieves SOTA on 38 of 60 public benchmarks (DocVQA 96.9, MathVista 85.6 in thinking mode, MMMU 77.9), outperforms OpenAI CUA and Claude 3.7 Sonnet on GUI agent tasks (ScreenSpot-Pro 60.9, OSWorld 36.7%) and 14 Poki games, and shows power-law scaling of OCR/grounding subcategory training losses; pretraining cost ~1.3M H800 GPU hours, and the model was available via the Volcano Engine API.

## Practical use

Offers a reusable reference for building multimodal models: the three-stage pretraining scheme with native-resolution vision encoding, dynamic frame-resolution video sampling with timestamp tokens, data rebalancing for rare visual concepts, the mixed RLHF/RLVR recipe, and hybrid parallelism and load-balancing infrastructure for asymmetric encoder-LLM architectures—useful for designing VLM data pipelines and evaluation frameworks.

## Evidence and limitations

Results are self-reported; some competitor scores were collected via API or cited from public reports in April 2025, and internal benchmarks include proprietary data, so independent verification is not possible. The model still has notable failure cases in fine-grained counting, 3D spatial imagination, combinatorial search reasoning, and hallucination suppression (which the report honestly lists), and scaling extrapolations and metric predictions hold only within a local range.

[Source](https://arxiv.org/pdf/2505.07062)
