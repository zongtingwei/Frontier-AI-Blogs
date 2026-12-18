# Hierarchical Text-Conditional Image Generation with CLIP Latents

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-13

OpenAI proposes a two-stage model: a prior first generates a CLIP image embedding from a text description, then a decoder conditioned on that embedding generates the image. According to the official report, explicitly generating image representations improves image diversity with minimal loss in photorealism and caption similarity; the decoder can also produce image variants that preserve semantics and style, and the CLIP joint embedding space enables zero-shot language-guided image editing. The decoder uses a diffusion model, and the prior compares autoregressive versus diffusion models, finding the diffusion approach more computationally efficient with better sample quality.

## Practical use

Useful for understanding the two-stage "prior + decoder" architecture for text-to-image generation and how CLIP embeddings support image diversity, variant generation, and zero-shot image editing.

## Evidence and limitations

The original text is a summary-level introduction with no specific data, model sizes, or evaluation results; the conclusions come from the authors' own claims without third-party verification details.

[Source](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents)
