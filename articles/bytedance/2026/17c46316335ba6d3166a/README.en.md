# VINCIE: Unlocking In-Context Image Editing from Video

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/ad7a382e905151b286cf0aadd15b20282c17ff9259941bd706384514c19eaa39.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-28

VINCIE learns in-context image editing using only native videos, without standalone image pairs. It sparsely samples video frames, uses a VLM to annotate transition text between frames, and uses GroundingDINO and SAM2 to generate region-of-editing (RoE) masks, building about 10 million interleaved multimodal sessions. It then jointly trains three proxy tasks—next-image prediction (NIP), current segmentation prediction (CSP), and next segmentation prediction (NSP)—on a Diffusion Transformer (3B and 7B, initialized from a video foundation model, trained on 256 H100s for about 30/150 hours), comparing full attention and block-causal attention variants. On MagicBrush multi-turn settings and the self-built MSE-Bench (100 five-turn editing instances, success judged by GPT-4o), the model reaches 25% success at turn 5 (48.7% for 7B+SFT), beating most academic baselines but trailing GPT-4o (62.7%) and Nano Banana; scaling training data from 0.25M to 10M sessions raises 5-turn success from 5% to 22%. Ablations show segmentation prediction mitigates subject position drift from video training and reduces artifact accumulation across turns, and the model exhibits untrained capabilities like multi-concept composition, story generation, and Chain-of-Editing.

## Practical use

Useful for understanding a pipeline that converts native video into interleaved image-text editing training data, the three proxy tasks and context-composition design, and the construction and evaluation protocol of the MSE-Bench multi-turn benchmark. The data-scale ablations, attention and RoPE ablations, and camera-motion decoupling strategy are directly relevant to training video-driven editing models.

## Evidence and limitations

Key results rely on GPT-4o automatic scoring (Pearson r of 0.4858 against human evaluation); in human evaluation the method's 5-turn success rate is only 7%, well below GPT-4o's 49.1%, and gaps to proprietary models remain. The T5 text encoder limits complex instruction understanding, VLM annotation accuracy is about 75.14% with recall about 69.06% (noisy labels), only 10M samples are annotated, and some ablations (e.g., Table 3) use intermediate checkpoints whose numbers are not directly comparable to other tables.

[Source](https://arxiv.org/pdf/2506.10941)
