# BFS-Prover Achieves New Formal-Proving Results with Simplified Search

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-02-25

BFS-Prover combines an LLM with best-first tree search, using expert iteration with adaptive filtering, DPO based on Lean4 error feedback, and length normalization, without relying on MCTS or value functions. LeanDojo connects data generation, training, and search in a closed loop. It reached 70.83% accuracy on MiniF2F under a fixed budget and 72.95% in cumulative evaluation, surpassing the systems compared in the article; it also proved five IMO problems in the test set, with the model and paper publicly released at publication.

## Practical use

It provides a relatively simple search baseline for automated theorem proving and shows how compiler negative feedback can become preference data and how path scoring can balance exploitation of likely paths with deeper exploration.

## Evidence and limitations

Results are limited to MiniF2F, the specified search budgets, and the cumulative evaluation protocol, and cannot be extrapolated to undergraduate, graduate, or open mathematical problems. The reported SOTA is relative to the listed systems and is not evidence of general mathematical ability.

[Source](https://seed.bytedance.com/en/blog/seed-research-new-sota-in-formal-mathematical-reasoning-bfs-prover-model-now-open-sourced)
