# Seedream 3.0 Technical Report: A Bilingual (Chinese-English) Image Generation Foundation Model

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/b03c96043dcdb51eea75520ac432ab89925c6653f6f9f44cbc102e25cf81e497.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-06-28

ByteDance's Seed team presents Seedream 3.0, a bilingual text-to-image foundation model. Data construction uses a defect-aware training paradigm (a defect detector trained on 15,000 human-annotated samples masks gradients in defective regions, expanding effective training data by 21.7%) plus a dual-axis collaborative sampling framework; pretraining adds mixed-resolution training (256² to 2048²), cross-modal RoPE, representation alignment loss (REPA, λ=0.5), and resolution-aware timestep sampling; post-training uses aesthetic-caption SFT and a VLM-based reward model scaled from 1B to over 20B parameters; inference is 4–8x faster via consistent noise expectation and importance timestep sampling, generating a 1K image in about 3.0 seconds. Reported results: first place on the Artificial Analysis arena with Arena ELO 1158; it leads Seedream 2.0, GPT-4o, Imagen 3, Midjourney v6.1, and FLUX1.1 Pro on human evaluation of the self-built Bench-377 and automatic metrics including EvalMuse (0.694) and HPSv2 (0.3011); usable text rendering reaches 94% in both Chinese and English (Chinese up 16% over Seedream 2.0); in portrait Elo (over 50,000 battles, 1193±11.1) it ties Midjourney v6.1; and it supports native 2K (2048×2048) output. Compared with GPT-4o, Seedream 3.0 is better at dense Chinese text and typography while GPT-4o is stronger on small English characters and LaTeX symbols; SeedEdit 1.6 beats GPT-4o and Gemini-2.0 on ID preservation and instruction following in image editing, though multi-image reference and multi-turn editing remain limitations.

## Practical use

The report documents full-pipeline engineering practice of the era's text-to-image models across data construction, pretraining, post-training, and inference acceleration, useful as reference for defect-aware data filtering, cross-modal positional encoding, scaling laws for VLM reward models, and few-step sampling acceleration. Its benchmark designs (Bench-377, 180+180 text prompts, 100 portrait prompts, Elo battles) also serve as evaluation methodology references.

## Evidence and limitations

Results are vendor self-reported; benchmarks (Bench-377, Internal-Align, Internal-Aes) and comparison setups were designed by the authors, and the Arena ELO is a snapshot at release time with limited timeliness. Some figures (e.g., overall Seedream 2.0 and Imagen 3 portrait scores in Figure 1) were substituted with other models' averages due to missing data; the GPT-4o comparison is a selected case study rather than large-scale systematic evaluation (as GPT-4o had no large-scale generation API at the time), and acceleration and quality claims lack independent third-party reproduction.

[Source](https://arxiv.org/pdf/2504.11346)
