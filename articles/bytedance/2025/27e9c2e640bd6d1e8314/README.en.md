# Seed1.5-Thinking: Advancing Superb Reasoning Models with Reinforcement Learning

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/45268f2d1d0f3983f403debd056f306aea2cee76c43c77bfa34bc47b9bd55fdd.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-04-10

ByteDance's Seed team released Seed1.5-Thinking in April 2025, a reasoning model with a MoE architecture (200B total, 20B activated parameters) that performs chain-of-thought reasoning before answering. Training starts with SFT on ~400k samples (300k verifiable questions + 100k non-verifiable data; truncated at 32,000 tokens, two epochs, peak LR 2×10⁻⁵), followed by unified RL using ~100k cleaned competition-level STEM problems, code problems with unit tests, ~10k auto-generatable and verifiable logic puzzles (e.g., 24-point, Sudoku), and non-verifiable data like creative writing. Rewards use a Seed-Thinking-Verifier that reasons (99.3% accuracy on a 456-sample human-labeled test set) plus a pairwise generative reward model; algorithms include VAPO/DAPO frameworks with Value-Pretraining, Decoupled-GAE, Clip-Higher, and dynamic sampling, and infrastructure uses streaming rollout (reported ~3x iteration speed vs. synchronous frameworks), TP/EP/CP+FSDP hybrid parallelism, and FP8 inference quantization. Scores: AIME 2024 86.7, AIME 2025 74.0, BeyondAIME 48.0, GPQA diamond 77.3, Codeforces pass@8 55.0, ARC-AGI 39.9, plus an 8.0% higher human-eval win rate on non-reasoning tasks vs. DeepSeek R1; the report also releases BeyondAIME (100 expert-written new math problems) and a benchmark built from ~12 recent Codeforces contests.

## Practical use

Offers a concrete recipe for large-scale RL training of reasoning models—data cleaning/construction (e.g., converting multiple-choice to fill-in-the-blank, integerizing answers), reasoning-based verifier design, stability techniques for long-CoT RLHF, and RL infrastructure—directly useful for reproducing or designing training pipelines; BeyondAIME enables finer-grained math evaluation.

## Evidence and limitations

All scores are self-reported, and some tasks (e.g., SWE-bench verified*) were run in an internal sandbox, so they may not be directly comparable with public results; the non-reasoning advantage relies on self-built test sets and human evaluation with incompletely disclosed samples and setups. AIME 2024 averages 32 samples per problem and GPQA 8, not directly comparable to single-run evaluations; RL algorithm ranking-consistency conclusions rest on limited ablation steps.

[Source](https://raw.githubusercontent.com/ByteDance-Seed/Seed-Thinking-v1.5/main/seed-thinking-v1.5.pdf)
