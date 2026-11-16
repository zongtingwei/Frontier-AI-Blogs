# Flamingo: A Visual Language Model for Few-Shot Learning

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1ab9af1df6d6c74c0ed712bb4ebdb2edd13bd3e76590ce0cd944cbb1d43593e2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-04-28

This report describes DeepMind's Flamingo visual language model series (April 2022), which takes arbitrarily interleaved image/video and text sequences and generates free text. It connects a frozen contrastively pretrained NFNet-F6 vision encoder (compressed to 64 visual tokens via a Perceiver Resampler) to a frozen language model, training only newly inserted gated xattn-dense cross-attention layers with zero-initialized tanh gating so outputs are unchanged at initialization. The largest model, Flamingo-80B (built on a frozen 70B Chinchilla, 80B total parameters), was trained for 15 days on 1536 TPUv4s using a weighted mix of unlabeled web data: M3W (~43M interleaved webpages), ALIGN (1.8B image-text pairs), LTIP (312M pairs), and VTP (27M video-text pairs). Across 16 image/video-language benchmarks, the report claims a single Flamingo model with few-shot prompting (up to 32 examples) substantially beats prior zero-shot/few-shot methods on all 16 and outperforms fine-tuned state-of-the-art models using roughly a thousand times more task data on 6 (e.g., VQAv2 67.6%, OKVQA 57.8%, COCO CIDEr 113.8 at 32 shots); fine-tuning set further records on VQAv2, VATEX, VizWiz, MSRVTTQA, and HatefulMemes. Ablations show interleaved data is critical for few-shot ability (removing M3W dropped total score from 68.4 to 46.9), and freezing pretrained components avoids catastrophic forgetting. The report notes limitations: classification trails contrastive models, inherited hallucination and bias risks, context-length constraints affecting VisDial and other 32-shot evaluations, and that the model is research-only and unreleased.

## Practical use

Useful for studying an early representative approach to fusing frozen LLMs with vision encoders: the gated xattn-dense layers, Perceiver Resampler, construction of the M3W multimodal web dataset, and gradient accumulation training are described in detail for replication or multimodal few-shot training designs. The ablation tables directly indicate the contribution of interleaved data, gating, and freezing, and the risk discussion (bias, hallucination, preliminary toxicity evaluation) offers a reference framework for multimodal safety assessment.

## Evidence and limitations

Results are self-reported 2022 evaluations on static test sets, with some dev benchmarks used for design decisions (11 held-out benchmarks were used separately for unbiased few-shot estimates); classification (ImageNet ~76-77% top-1) still trails contrastive models and the encoder's own zero-shot performance. Few-shot performance saturates beyond 32 shots, prompts longer than the training length degrade performance sharply, the bias/toxicity analysis is a preliminary Zhao et al. (2021) COCO gender/skin-tone split evaluation where failure to reject the null is not evidence of no difference, and the unreleased model means numbers cannot be extrapolated to later versions or other implementations.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/tackling-multiple-tasks-with-a-single-visual-language-model/flamingo.pdf)
