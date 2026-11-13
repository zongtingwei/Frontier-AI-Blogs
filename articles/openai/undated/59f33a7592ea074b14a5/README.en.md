# DALL-E 3 Technical Report: Improving Text-to-Image Prompt Following with Better Synthetic Captions

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/dfe68ac1edfbafa443c5a9567c9338478e0f15126b5ca5d1d63c49d87393a62f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report attributes poor text-to-image prompt following primarily to noisy, incomplete training captions and proposes jointly training a captioner with CLIP image embeddings and language modeling, then using two fine-tuning rounds to produce short synthetic captions (SSC) and descriptive synthetic captions (DSC) for recaptioning the training set. Ablations use the same T5-conditioned U-Net latent diffusion model, trained for 500,000 steps with batch size 2,048, or roughly one billion image examples, and evaluated with ViT-B/32 CLIP Score: every synthetic-caption model outperforms the original-caption-only baseline, with scores increasing across synthetic proportions of 65%, 80%, 90%, and 95%; because models adapt to long captions, the report also introduces GPT-4-based inference-time prompt upsampling to expand short prompts into detailed descriptions. DALL-E 3, trained with 95% synthetic and 5% original captions, outperforms comparison models on MSCOCO CLIP Score (32.0 versus DALL-E 2's 31.4 and SDXL's 30.5), GPT-V-evaluated Drawbench (70.4% for short prompts and 81.0% for long prompts), and T2I-CompBench color, shape, and texture binding, while leading Midjourney v5.2, SDXL, and DALL-E 2 in human-preference Elo evaluations of prompt following, style, and coherence; these comparisons cannot isolate the effect of synthetic captions because the model includes other improvements without corresponding ablations.

## Practical use

Training a dedicated captioner to rewrite image–text pairs provides a reusable data-quality approach to systematically improving prompt following, with useful references in the caption-mixture experiments, GPT-4 prompt-upsampling templates, and GPT-V and human evaluation protocols. Samples and evaluation code released on GitHub support reproducible comparisons.

## Evidence and limitations

Model architecture and training details are undisclosed, so performance cannot be attributed solely to synthetic captions; DALL-E 3 remains unreliable on spatial terms such as left, right, below, and behind, text rendering with missing or extra characters, and specific names such as species names, which the report attributes to similar captioner weaknesses and T5 encoder characteristics. MSCOCO evaluation may be affected by training-data leakage, GPT-V evaluation performs near chance on counting tasks and needs human supplementation, and safety and bias evaluations are covered separately in the DALL-E 3 system card.

[Source](https://cdn.openai.com/papers/dall-e-3.pdf)
