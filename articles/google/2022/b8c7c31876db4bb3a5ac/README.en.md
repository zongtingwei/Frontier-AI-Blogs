# General-purpose, long-context autoregressive modeling with Perceiver AR

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/dff1ac245e60743f88070788c9de0c86d64368e74a4856d96dbcd621ec215a5a.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-02-15

Perceiver AR is a modality-agnostic autoregressive architecture that uses causal-masked cross-attention to compress long inputs (over 100k tokens) into a small set of latents, then applies causal-masked self-attention over the latent stack, decoupling input length from model depth. The report shows the model can accurately handle dependencies at 130k token distance on a synthetic copying task, and achieves state-of-the-art or competitive density estimation on ImageNet 64x64 (3.40 bits/dim), PG-19 (test ppl 28.9), an internal books dataset, Wikitext-103, MAESTRO symbolic music, and SoundStream audio. It also demonstrates that latent count can be varied at test time to trade compute for quality, with training faster than standard Transformers and Transformer-XL at long context.

## Practical use

Useful for researchers modeling long sequences (long text, images, music, audio): it details architecture design, causal masking, rotary position encodings, cross-attention dropout, inference-time activation caching, reproducible benchmark configurations, and the code was publicly released at google-research/perceiver-ar.

## Evidence and limitations

Results reflect the report's experimental settings and TPUv2/v3 environments; contexts beyond 2k tokens on PG-19 gave no gains (authors cite a similar finding by Sun et al. 2021), and increasing context to 4096/8192 on Wikitext-103 was harmful. The books dataset is internal and unpublished; image and audio results are density estimates and samples requiring independent quality assessment, and test-time latent flexibility depends on position-specific parameters not learned during training.

[Source](https://arxiv.org/pdf/2202.07765)
