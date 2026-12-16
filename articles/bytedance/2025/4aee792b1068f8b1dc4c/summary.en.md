---
article_id: 4aee792b1068f8b1dc4c
source_content_hash: 5ff17df79809c2c0a00d3faa968dee2a2dd03b7df56cea71b8d36242689e4646
source_summary_hash: 151851c206e0cbd6ef3826029e58a4f00ba8605e0dc1393f62e5921d961d3209
generated_at: '2026-12-16T04:24:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Seedream 3.0 ranks first at Artificial Analysis Text to Image Model
  Leaderboard with an Arena ELO
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:03+00:00'
  input_hash: ccb8d8402498b7b3e297fa99125284f65b0ec71751bcc4a427b8c4aeb9b493ec
---

# Seedream 3.0 Technical Report: A Bilingual (Chinese-English) Image Generation Foundation Model

ByteDance's Seed team presents Seedream 3.0, a bilingual text-to-image foundation model. Data construction uses a defect-aware training paradigm (a defect detector trained on 15,000 human-annotated samples masks gradients in defective regions, expanding effective training data by 21.7%) plus a dual-axis collaborative sampling framework; pretraining adds mixed-resolution training (256² to 2048²), cross-modal RoPE, representation alignment loss (REPA, λ=0.5), and resolution-aware timestep sampling; post-training uses aesthetic-caption SFT and a VLM-based reward model scaled from 1B to over 20B parameters; inference is 4–8x faster via consistent noise expectation and importance timestep sampling, generating a 1K image in about 3.0 seconds. Reported results: first place on the Artificial Analysis arena with Arena ELO 1158; it leads Seedream 2.0, GPT-4o, Imagen 3, Midjourney v6.1, and FLUX1.1 Pro on human evaluation of the self-built Bench-377 and automatic metrics including EvalMuse (0.694) and HPSv2 (0.3011); usable text rendering reaches 94% in both Chinese and English (Chinese up 16% over Seedream 2.0); in portrait Elo (over 50,000 battles, 1193±11.1) it ties Midjourney v6.1; and it supports native 2K (2048×2048) output. Compared with GPT-4o, Seedream 3.0 is better at dense Chinese text and typography while GPT-4o is stronger on small English characters and LaTeX symbols; SeedEdit 1.6 beats GPT-4o and Gemini-2.0 on ID preservation and instruction following in image editing, though multi-image reference and multi-turn editing remain limitations.

## Practical use

The report documents full-pipeline engineering practice of the era's text-to-image models across data construction, pretraining, post-training, and inference acceleration, useful as reference for defect-aware data filtering, cross-modal positional encoding, scaling laws for VLM reward models, and few-step sampling acceleration. Its benchmark designs (Bench-377, 180+180 text prompts, 100 portrait prompts, Elo battles) also serve as evaluation methodology references.

## Evidence and limitations

Results are vendor self-reported; benchmarks (Bench-377, Internal-Align, Internal-Aes) and comparison setups were designed by the authors, and the Arena ELO is a snapshot at release time with limited timeliness. Some figures (e.g., overall Seedream 2.0 and Imagen 3 portrait scores in Figure 1) were substituted with other models' averages due to missing data; the GPT-4o comparison is a selected case study rather than large-scale systematic evaluation (as GPT-4o had no large-scale generation API at the time), and acceleration and quality claims lack independent third-party reproduction.

[Source](https://arxiv.org/pdf/2504.11346)
