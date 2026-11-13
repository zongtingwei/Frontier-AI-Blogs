---
article_id: 037740aca2c3ab83f801
source_content_hash: 0776dbf6fc2f0b461f203c3a29cc2865d248ffbe5227e44d8c7e2634290d5fe0
source_summary_hash: 82a95057af2464043b6451b89e7fe347cf7e034b6005ce656e61f790df7d4477
generated_at: '2026-11-13T15:28:30+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'we propose a two-stage model: a prior that generates a CLIP image
  embedding given a text caption'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:38:21+00:00'
  input_hash: 3806dcd9e1ecbd828054cf29de0af47b0afe94afe357143f40cf1c9184a62ee5
---

# unCLIP Technical Report: Hierarchical Text-Conditional Image Generation with CLIP Latents

unCLIP uses two stages with CLIP frozen during training: an autoregressive (AR) or diffusion prior generates a CLIP image embedding z_i from text, and a diffusion decoder generates an image conditioned on that embedding and optionally the text; the decoder is a 3.5B-parameter GLIDE-architecture model, followed by two diffusion upsamplers that increase resolution from 64×64 to 256×256 and then 1024×1024, while the AR prior retains 319 of 1,024 principal components of the CLIP embedding through PCA before quantized prediction and the diffusion prior models continuous vectors directly. The diffusion prior consistently outperforms the AR prior, achieving zero-shot MS-COCO FID of 10.39 versus 10.63 for the AR prior and 12.24 for GLIDE; human evaluations find substantially greater diversity than GLIDE but little difference in realism, with the diffusion-prior model winning 48.9%±3.1% of realism comparisons. The method also supports image variations, embedding interpolation, zero-shot image editing driven by text-difference vectors, and probes of CLIP's latent space—for example, a decoder still produces an apple rather than an iPod under a typographic attack—and the report describes a product-oriented version incorporating inpainting and other changes, trained on aesthetically and safety-filtered data.

## Practical use

The report provides unCLIP's technical details, model sizes, and training hyperparameters, supporting comparisons of diversity–fidelity trade-offs and replication of prior and decoder designs. Image variations and PCA reconstructions also offer ways to analyze the structure of CLIP's latent space.

## Evidence and limitations

Results rely on OpenAI's proprietary datasets of approximately 250M images for the generation stack and 650M for CLIP training, without direct training on the MS-COCO training set; human evaluations use n=1,000, with uncertainty reported as 95% confidence intervals. The report acknowledges weaker attribute binding, coherent text rendering, and complex-scene detail than GLIDE, as well as increased compute costs at higher base resolutions; the product model uses additional filtering and safety modifications and therefore differs from the paper's setup.

[Source](https://arxiv.org/pdf/2204.06125)
