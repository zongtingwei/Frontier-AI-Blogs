---
article_id: 6ffacd1de440ff9af1ae
source_content_hash: a4a9248206500a9274e0d24e63fa02bf854615d14ef08f860c8986eb98c4cc69
source_summary_hash: 18ac0f6b1967b7fdea92c4d3d77d2dc424354299833adad8505ea074fbc71d4f
generated_at: '2026-11-16T15:50:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a single Flamingo model can achieve a new state of the art for few-shot
  learning
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: 60f1309dad3a4ddccfb1d33762c4885f7c7e89292e2a9df1b6af7b1c074f42a6
---

# Flamingo: A Visual Language Model for Few-Shot Learning

This report describes DeepMind's Flamingo visual language model series (April 2022), which takes arbitrarily interleaved image/video and text sequences and generates free text. It connects a frozen contrastively pretrained NFNet-F6 vision encoder (compressed to 64 visual tokens via a Perceiver Resampler) to a frozen language model, training only newly inserted gated xattn-dense cross-attention layers with zero-initialized tanh gating so outputs are unchanged at initialization. The largest model, Flamingo-80B (built on a frozen 70B Chinchilla, 80B total parameters), was trained for 15 days on 1536 TPUv4s using a weighted mix of unlabeled web data: M3W (~43M interleaved webpages), ALIGN (1.8B image-text pairs), LTIP (312M pairs), and VTP (27M video-text pairs). Across 16 image/video-language benchmarks, the report claims a single Flamingo model with few-shot prompting (up to 32 examples) substantially beats prior zero-shot/few-shot methods on all 16 and outperforms fine-tuned state-of-the-art models using roughly a thousand times more task data on 6 (e.g., VQAv2 67.6%, OKVQA 57.8%, COCO CIDEr 113.8 at 32 shots); fine-tuning set further records on VQAv2, VATEX, VizWiz, MSRVTTQA, and HatefulMemes. Ablations show interleaved data is critical for few-shot ability (removing M3W dropped total score from 68.4 to 46.9), and freezing pretrained components avoids catastrophic forgetting. The report notes limitations: classification trails contrastive models, inherited hallucination and bias risks, context-length constraints affecting VisDial and other 32-shot evaluations, and that the model is research-only and unreleased.

## Practical use

Useful for studying an early representative approach to fusing frozen LLMs with vision encoders: the gated xattn-dense layers, Perceiver Resampler, construction of the M3W multimodal web dataset, and gradient accumulation training are described in detail for replication or multimodal few-shot training designs. The ablation tables directly indicate the contribution of interleaved data, gating, and freezing, and the risk discussion (bias, hallucination, preliminary toxicity evaluation) offers a reference framework for multimodal safety assessment.

## Evidence and limitations

Results are self-reported 2022 evaluations on static test sets, with some dev benchmarks used for design decisions (11 held-out benchmarks were used separately for unbiased few-shot estimates); classification (ImageNet ~76-77% top-1) still trails contrastive models and the encoder's own zero-shot performance. Few-shot performance saturates beyond 32 shots, prompts longer than the training length degrade performance sharply, the bias/toxicity analysis is a preliminary Zhao et al. (2021) COCO gender/skin-tone split evaluation where failure to reject the null is not evidence of no difference, and the unreleased model means numbers cannot be extrapolated to later versions or other implementations.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/tackling-multiple-tasks-with-a-single-visual-language-model/flamingo.pdf)
