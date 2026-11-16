# TrailBlazer: Sample-Efficient Monte-Carlo Planning (NIPS 2016)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/45c1bd6ffe27075f91b387d8c9b3b39da96da6cc40af49d3386481206ab3221e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes TrailBlazer, a Monte-Carlo planning algorithm for MDPs with a generative model, handling both finite and infinite numbers of next states N. It uses a planning tree with alternating MAX (action maximization) and AVG (state expectation) nodes, splitting each query request into a bias-controlling parameter ε and a variance-controlling parameter m, unlike prior optimistic methods that rely on a single confidence interval. MAX nodes prune suboptimal actions via upper and lower bounds, while AVG nodes, once an action is fixed, keep only the top m samples and discard extra nodes sampled to identify the action, avoiding over-refined paths. Theoretical results include PAC consistency (Theorem 1) and two problem-dependent sample complexity bounds: for finite N, (1/ε)^max(2, log(Nκ)/log(1/γ)), improving on the worst-case bound of Szörényi et al.'s StOP, where κ characterizes the branching factor of the near-optimal node set; for infinite N with finite difficulty measure d, the expected complexity is (1/ε)^(2+d), reaching the Monte-Carlo order of 1/ε² when the action gap along near-optimal paths is non-vanishing (d=0). The algorithm naturally supports anytime running, is simple to implement, and is numerically efficient.

## Practical use

Useful for understanding structure-adaptive tree-search planning when a generative model is available; its bias-variance-separated query design, the definitions of the near-optimal node set (κ, d), and the trick of discarding extra samples to control sample count are directly relevant to designing or analyzing MCTS-style algorithms and theoretical sample complexity bounds.

## Evidence and limitations

All conclusions are theoretical analyses and guarantees from the NIPS 2016 report, which includes no numerical experiments on specific environments for comparison. The infinite-N complexity bound holds in expectation rather than with high probability, and κ and d are problem-dependent quantities that are typically hard to compute directly in practice.

[Source](https://proceedings.neurips.cc/paper_files/paper/2016/file/7b4773c039d539af17c883eb9283dd14-Paper.pdf)
