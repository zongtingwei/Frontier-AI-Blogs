# PaLI-3 Vision Language Models: Smaller, Faster, Stronger

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/d4767d1ee3f2a08edd41b668b0e38317e5d8387a14027638763aa0f3ce344c46.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-10-17

PaLI-3 is a ~5B-parameter vision-language model combining a 2B SigLIP contrastively pretrained ViT-G/14 encoder with a 3B UL2 encoder-decoder, trained in four stages: SigLIP contrastive pretraining on filtered WebLI (~40% retained), multimodal training with the frozen encoder (100+ languages, including PDF document data), a resolution curriculum up to 812×812 and 1064×1064, and task-specific fine-tuning. Within the PaLI framework, SigLIP pretraining slightly trails classification pretraining (JFT) on few-shot linear probing but substantially outperforms it after integration, improving TextVQA and RefCOCO by roughly 13–21 points. Without OCR input, PaLI-3 averages 4.4 points above prior SOTA across 8 visually-situated text benchmarks (TextVQA 79.51, DocVQA 87.6) and trails by only 0.7 with OCR; it achieves RefCOCO mIoU 77.33 (RefCOCO+ 73.53, G-Ref 72.72), slightly exceeding PolyFormer; sets then-new SOTA on MSR-VTT-QA and ActivityNet-QA without any video pretraining data; and its 2B SigLIP ViT-G reaches then-SOTA on Crossmodal-3600 multilingual retrieval (36 languages) with 44.0% average text-to-image recall@1 vs 28.5% for the classification-pretrained ViT-e. Fairness evaluations show low toxicity and abuse rates on FairFace and MIAP with low person-detection error across subgroups, and demographic parity analysis finds most occupation gender log-perplexity gaps within 95% confidence intervals, though 'bodybuilder' and 'plumber' skew toward male association.

## Practical use

The report shows how the vision encoder's pretraining objective (contrastive vs classification) differentially affects downstream multimodal capabilities, especially localization and visually-situated text understanding. Its staged training recipe (contrastive pretraining, data mixture, resolution scaling) and VQ-VAE masked-token segmentation approach offer a reference for building mid-sized VLMs, and its systematic fairness/bias protocol (MIAP, FairFace, CelebA, Perspective API) is reusable for model audits.

## Evidence and limitations

Results are from a research preprint (arXiv:2310.09199v2) against benchmarks and official servers at publication time, not a product availability statement; PaLI-3 trails the larger 55B PaLI-X on AI2D and ChartQA due to weaker reasoning, and lags video captioning SOTA by about 3 CIDEr points on average. Because video data was re-collected, some evaluation datasets are effectively over 10% smaller than public splits; few-shot linear probing shows SigLIP representations are less linearly separable; video ability reflects generalization since no video data was pretrained on; and fairness evaluations exclude slices with fewer than 20 samples, with FairFace/MIAP covering only some demographic attributes.

[Source](https://arxiv.org/pdf/2310.09199)
