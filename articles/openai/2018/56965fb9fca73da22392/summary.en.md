---
article_id: 56965fb9fca73da22392
source_content_hash: 919ea24cd3338e47d40792303a271a5b0b6dc7f1a141333d561602905e5dc5b3
source_summary_hash: 8800e8d3f566421042f79f46e56e8562897c8df4adbbd665c82a430363466a16
generated_at: '2026-11-13T15:28:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: "a new reinforcement learning (RL) benchmark based on\n           \
  \                                    the Sonic the HedgehogTM video game franchise"
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: dc8dc63402e690502565ed87566b12c895abddc129494f4247822d1daabe8bd7
---

# Gotta Learn Fast: A Sonic-Based Benchmark for Generalization in Reinforcement Learning

This technical benchmark report, resembling a system or model card, introduces a Gym Retro benchmark for cross-task generalization in transfer learning and few-shot RL, using 58 saved levels defined by ROM, zone, and act combinations from Sonic 1, Sonic 2, and Sonic 3 & Knuckles; its 11 test levels are acts randomly selected from zones with multiple acts, so they largely share training textures and objects but differ in layout. The environment requires frame skip 4 and stochastic delays with probability 0.25 through sticky frame skip to deter scripted solutions, combines horizontal-displacement rewards normalized to 9,000 for completing a level with a completion bonus declining linearly from 1,000 to 0, and evaluates each test level for one million time steps. Reported scores are 2,748.6 for Rainbow, 1,904.0 for the non-deep-learning scripted method JERK, 1,488.8 for PPO, 3,127.9 for Joint PPO, which jointly trains on all training levels before fine-tuning, 2,969.2 for Joint Rainbow, and 7,438.2 for humans; Joint PPO scores about 100% higher than ordinary PPO, demonstrating transfer from training levels, but its advantage over the best result trained from scratch is modest and scores remain far below the full-score range of 9,000–10,000.

## Practical use

The benchmark provides a standardized training/test split, independent evaluation of each test level for one million time steps, detailed reward design, and six baseline scores for reproducing comparisons or developing transfer and few-shot RL algorithms. Per-level results in Appendices C and D help identify levels where generalization is difficult.

## Evidence and limitations

Results are limited to three Sonic games and the hyperparameter settings in the 2018 report, with only three random seeds per baseline and substantial uncertainty, so the findings cannot be generalized to other RL tasks. The report acknowledges that full scores of 9,000–10,000 remain out of reach, Sonic-specific techniques might outperform general meta-learning methods, levels may be completed within one million steps without transfer, and mastering levels partly involves memorization.

[Source](https://arxiv.org/pdf/1804.03720)
