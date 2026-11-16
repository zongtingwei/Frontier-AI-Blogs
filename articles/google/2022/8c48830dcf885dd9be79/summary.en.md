---
article_id: 8c48830dcf885dd9be79
source_content_hash: d95595365728d41f19f9057000a9a0c1b2eb0b542a456cea9adbd39dea93ecf9
source_summary_hash: 49e2ff0c373853980ba4021b43ddf83ea1765745ff8cefd70af3cd73105b61a3
generated_at: '2026-11-16T15:50:26+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Imagen achieves a new state-of-the-art FID score of 7.27 on the COCO
  dataset
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:46+00:00'
  input_hash: cce74755bdcd5481c9944795b68930ccc91ddb489a05b114e499cd165c7db8a3
---

# Imagen Technical Report: Text-to-Image Diffusion Models with Large Language Models

Imagen is a cascaded text-to-image diffusion model: a frozen T5-XXL (4.6B parameters) text encoder maps text to embeddings, a 64x64 base diffusion model generates images, and two text-conditioned super-resolution diffusion models upscale to 256x256 and 1024x1024, all using classifier-free guidance. Key findings are that large language models pretrained on text alone are effective text encoders, scaling the text encoder improves sample quality and image-text alignment more than scaling the U-Net, and the report introduces dynamic thresholding to support larger guidance weights plus a faster, more memory-efficient Efficient U-Net. Imagen achieved a COCO zero-shot FID-30K of 7.27, beating DALL-E 2 (10.39) and GLIDE (12.24), with human raters judging its image-text alignment comparable to COCO reference images; it also introduces DrawBench (~200 prompts across 11 categories), where humans rated Imagen above DALL-E 2, GLIDE, Latent Diffusion, and VQ-GAN+CLIP. Training used ~460M internal image-text pairs plus ~400M from Laion.

## Practical use

Useful for understanding key design rationale in text-to-image diffusion: scaling a frozen LLM text encoder, sampling techniques like dynamic thresholding and noise conditioning augmentation, text cross-attention conditioning, and the DrawBench benchmark's composition and human evaluation protocol—directly relevant to designing or evaluating such systems.

## Evidence and limitations

The report acknowledges training data came from insufficiently audited web-scraped datasets; auditing found LAION-400M contained inappropriate content, the model inherits social biases (internal evaluation showed a tendency to generate lighter-skinned people and images reflecting Western gender stereotypes), and fidelity drops for people (preference rate rose from 39.5% to 43.9% when people were removed), so code and demos were not released at the time. FID and CLIP scores have inherent limitations, and human evaluations used specific COCO and DrawBench prompt sets, so results may not generalize.

[Source](https://arxiv.org/pdf/2205.11487)
