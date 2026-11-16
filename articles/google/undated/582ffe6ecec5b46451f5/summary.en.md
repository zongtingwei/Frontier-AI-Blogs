---
article_id: 582ffe6ecec5b46451f5
source_content_hash: a3c5aab8378ea4000475fc34ff38491f8afcb8835551acf67e35aeafb95ab6f7
source_summary_hash: ec6c75eb2c9d9d85697714a499f874d6740e7157d6b43265a5ad41db66f60d49
generated_at: '2026-11-16T15:52:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The first options added hurt exploration, but when enough
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:37+00:00'
  input_hash: 6c85b28183ce76234cd369a512da3bd5ddb8d7f482b220ecf23b92da6ceeebf0
---

# A Laplacian Framework for Option Discovery in Reinforcement Learning

The report proposes using graph Laplacian eigendecomposition (proto-value functions, PVF) to discover options in reinforcement learning. The core concept is the eigenpurpose: an intrinsic reward r(s,s') = e'(φ(s')−φ(s)) defined by a principal direction of the learned representation, whose optimal policy is called an eigenbehavior, yielding eigenoptions; these options are task-independent, cover the whole state space, and operate at different timescales. The report proves every eigenoption must have a termination state (Theorem 3.1) and introduces an incidence-matrix-based sampling algorithm that is equivalent to the Laplacian method in the tabular case (Theorem 5.1), extendable to linear function approximation. Experiments were run on a 10×10 grid, I-Maze, a 4-room domain, and Atari 2600 games (ALE, 1,024-bit RAM states, SVD over 25,000 sampled transitions): measured by diffusion time, adding enough eigenoptions clearly improved exploration over a pure random walk with primitive actions, but adding only a few options actually hurt exploration; using only bottleneck (doorway) options also improved diffusion time. In reward-accumulation experiments using Q-Learning (α=0.1, γ=0.9), 64 options worked best, and performance was fairly robust to the number of options. In Atari, option #445 in Freeway scored 28 without any external reward, close to the then state-of-the-art algorithms.

## Practical use

Useful for researchers interested in task-independent skill discovery and option construction in hierarchical RL: the report gives a clear definition of eigenpurpose, a termination proof, a sampling-based algorithm (with an equivalence theorem to Laplacian eigenvectors), and two ideas for evaluating options' exploration value—the diffusion time metric, and empirical findings that few options can hinder exploration and that bottleneck options are unsuitable for exploration—applicable to designing exploration strategies or comparison experiments.

## Evidence and limitations

The main experiments are limited to small grid domains with deterministic transitions and I-Maze; the function approximation results on Atari are self-described as anecdotal evidence, and option evaluation relies on a greedy approximation using simulator lookahead, with the Freeway score being a result of its time not systematically compared against other methods. The best result with 64 options means the number of options is an additional model-selection parameter.

[Source](https://proceedings.mlr.press/v70/machado17a/machado17a.pdf)
