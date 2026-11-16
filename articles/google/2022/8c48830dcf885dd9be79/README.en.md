# Imagen Technical Report: Text-to-Image Diffusion Models with Large Language Models

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0c168c11ddb3757d82a8f45355118df679bbd254364cc3370dfb3034b396c53a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-05-23

Imagen is a cascaded text-to-image diffusion model: a frozen T5-XXL (4.6B parameters) text encoder maps text to embeddings, a 64x64 base diffusion model generates images, and two text-conditioned super-resolution diffusion models upscale to 256x256 and 1024x1024, all using classifier-free guidance. Key findings are that large language models pretrained on text alone are effective text encoders, scaling the text encoder improves sample quality and image-text alignment more than scaling the U-Net, and the report introduces dynamic thresholding to support larger guidance weights plus a faster, more memory-efficient Efficient U-Net. Imagen achieved a COCO zero-shot FID-30K of 7.27, beating DALL-E 2 (10.39) and GLIDE (12.24), with human raters judging its image-text alignment comparable to COCO reference images; it also introduces DrawBench (~200 prompts across 11 categories), where humans rated Imagen above DALL-E 2, GLIDE, Latent Diffusion, and VQ-GAN+CLIP. Training used ~460M internal image-text pairs plus ~400M from Laion.

## Practical use

Useful for understanding key design rationale in text-to-image diffusion: scaling a frozen LLM text encoder, sampling techniques like dynamic thresholding and noise conditioning augmentation, text cross-attention conditioning, and the DrawBench benchmark's composition and human evaluation protocol—directly relevant to designing or evaluating such systems.

## Evidence and limitations

The report acknowledges training data came from insufficiently audited web-scraped datasets; auditing found LAION-400M contained inappropriate content, the model inherits social biases (internal evaluation showed a tendency to generate lighter-skinned people and images reflecting Western gender stereotypes), and fidelity drops for people (preference rate rose from 39.5% to 43.9% when people were removed), so code and demos were not released at the time. FID and CLIP scores have inherent limitations, and human evaluations used specific COCO and DrawBench prompt sets, so results may not generalize.

[Source](https://arxiv.org/pdf/2205.11487)
