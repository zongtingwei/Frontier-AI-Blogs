---
article_id: a28bf580069a40148c2c
source_content_hash: 19457cc6473e6431cd6764674610dfe51fe30153a592b54af62bfd61b938ba76
source_summary_hash: 0e240e8cd9a042433607fb4215ea1754712d2785e94726d42dc7263ce2e4017c
generated_at: '2026-11-16T15:51:13+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our program AlphaGo achieved a 99.8% winning rate against other Go
  programs, and defeated the human European Go champion by 5 games to 0
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: d3da1796c60c0f56bf185f4e6ce00c2c745c70d528a6e363bd5b3725c49cc5c6
---

# Mastering the game of Go with deep neural networks and tree search

AlphaGo combines a value network for position evaluation and a policy network for move selection with a novel Monte Carlo tree search. Training proceeded in three steps: a 13-layer supervised policy network trained on ~30 million KGS expert positions reached 57.0% move-prediction accuracy (prior best 44.4%); self-play reinforcement learning produced an RL policy network that beat Pachi (100k simulations per move) 85% of the time without search; and a value network regressed on 30 million positions from separate self-play games achieved train/test MSE of 0.226/0.234, matching RL policy rollout accuracy at ~1/15,000 the compute. Running with 40 threads on 48 CPUs and 8 GPUs, the single-machine version won 99.8% (494/495) against other Go programs, and the distributed version (1202 CPUs, 176 GPUs) reached Elo 3140. On October 5–9, 2015, AlphaGo defeated European Go champion Fan Hui (2-dan pro) 5–0, the first win by a computer against a professional on a full board without handicap.

## Practical use

A classic reference for combining deep reinforcement learning with tree search: supervised initialization, self-play improvement, value-network data construction to avoid overfitting, and APV-MCTS asynchronous/distributed implementation; ablations (value-only, rollout-only, best mixed at λ=0.5) and hardware scaling data inform search–evaluation system design.

## Evidence and limitations

Results are specific to Go, a perfect-information zero-sum game, and evaluation relied on internal tournaments and BayesElo estimates; opponents were limited to then-current programs and Fan Hui, not world top professionals. Match conditions (7.5 komi, Chinese rules, time controls) were chosen by Fan Hui in advance, and only five formal games limit statistical sample size.

[Source](https://storage.googleapis.com/deepmind-media/alphago/AlphaGoNaturePaper.pdf)
