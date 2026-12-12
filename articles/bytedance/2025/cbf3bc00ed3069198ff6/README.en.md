# Seed-X: Building Strong Multilingual Translation LLM with 7B Parameters

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/d9805b48f233530423a1d9a3c4ac35b53e94835004a94aea8ac5ccb3d0a34181.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-08-22

ByteDance Seed's open-source Seed-X translation model family (7B, based on Mistral-7B with vocabulary extended to 65,269) includes instruct, RL, and reward models. Pretraining spans three stages—general (roughly 6 trillion monolingual tokens, mostly Chinese-English), multilingual-dominant, and parallel-only—covering 28 languages, with bilingual data built and refined via weak-to-strong iteration. Post-training uses SFT on 236K instances (including CoT data annotated by professional linguists) followed by PPO, with rewards from ~20K human preference pairs and reference-free DuPO bidirectional-translation rewards, deliberately excluding BLEU/BLEURT/COMET. On FLORES-200 (756 directions) and WMT-25, Seed-X-PPO averages BLEURT 76.25 and COMET 90.81, comparable to very large closed models like Gemini-2.5-Pro, GPT-4o, and Claude-3.5 and clearly beating larger open models such as Gemma3-27B and Qwen3-235B-A22B; in human evaluation (0–4 scale), it averages 3.73 across 14 directions, ranking first with the strongest EN⇒XX performance. Training insights: monolingual data quality/diversity improves translation (200B monolingual tokens raised factual accuracy from 59.1% to 67.7%), language-tag separators beat alternatives, and adding parallel data during instruction tuning hurts performance.

## Practical use

Provides a complete reusable recipe for building translation-focused LLMs, including three-stage pretraining data ratios, CoT annotation, PPO/DuPO reward design, and ablation findings. Open weights are usable for 28-language translation or as a research baseline, and the Seed-X-Challenge test set evaluates hard cases like slang, idioms, and internet language.

## Evidence and limitations

The model deliberately excludes STEM, code, and reasoning data, so general abilities like coding are limited, and the parallel-only stage degraded some core language ability and English reasoning. Tier-1 closed models retain clear advantages in low-resource directions; human evaluation was organized by the project team and covered only Chinese/English to 7 languages; the report dates to August 2025 with comparisons against model versions available at that time.

[Source](https://arxiv.org/pdf/2507.13618)
