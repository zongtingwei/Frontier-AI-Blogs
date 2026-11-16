# MaskBit: Embedding-free Image Generation via Bit Tokens

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/cbbf09d2bf3aa28f4f9442190b41f35dec0ef995136c8af0ff287b13d9cc89b0.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This technical report systematically studies VQGAN tokenizer design and training, improving Taming-VQGAN step by step (removing attention blocks, symmetric architecture, larger channel capacity, swapping LPIPS VGG perceptual loss for ResNet50 logits, improved discriminator, EMA, longer training) to release open-source VQGAN+, lowering ImageNet 256×256 reconstruction rFID from 7.94 to 1.66. It then uses Lookup-Free Quantization (LFQ) to binarize latent embeddings by sign into K-bit tokens, observing that bit tokens carry structured semantics (flipping a single bit still yields semantically similar reconstructions). Building on this, MaskBit is an embedding-free generation model where a Stage-II transformer directly generates images from bit tokens (masked bits represented as zeros, tokens split into bit groups for partial masking, two groups working best); a 305M-parameter generator achieves gFID 1.52 on ImageNet 256×256 class-conditional generation at 256 sampling steps (1.62–1.65 at 64 steps), surpassing MAGVIT-v2, MDTv2, and MAR-H, with ablations showing gains from embedding-free Stage-I and Stage-II, 14 bits as optimal, and continued improvement with more sampling steps.

## Practical use

Provides a fully reproducible, high-performance VQGAN+ training recipe and ablation roadmap usable directly for building image-generation tokenizers, and demonstrates the feasibility of embedding-free bit-token generation; the code is open-sourced on GitHub, making it a useful reference for those studying masked-transformer generation and tokenizer design.

## Evidence and limitations

Results are limited to ImageNet 256×256 class-conditional generation and inherit the dataset's single-foreground-object bias, with no qualitative comparison to text-to-image methods trained on large-scale datasets like LAION; combining VQGAN+ with diffusion models was not explored due to compute cost, FID as a metric only measures distributional similarity and is itself criticized, ablations used shorter training schedules, and sampled results show roughly ±0.02 FID random fluctuation.

[Source](https://arxiv.org/pdf/2409.16211)
