# Formal Mathematics Statement Curriculum Learning: Expert Iteration with GPT-f in Lean

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/971d3dac36f4e07706b145ff9010e94f9cdeb149774ad90a7951dd15317c1460.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-02-03

The report (arXiv:2202.01344) applies expert iteration (alternating proof search and training) to the GPT-f language model in the Lean theorem proving environment and introduces the lean-gym REPL interface to parallelize proof search. The 774M-parameter decoder-only Transformer is pretrained on GPT-3-processed CommonCrawl (300B tokens) and an updated WebMath corpus (72B tokens), then fine-tuned on tactic and mix1 datasets extracted from mathlib, using the proofstep objective and a new proofsize objective (estimating proof length with 11 buckets) to guide best-first search. After 8 iterations on mathlib-train, mathlib-valid pass@1 rose from 56.3% to 62.6%; on 5600 statements from a synthetic inequality generator (difficulty controlled by combinational depth ND and expression complexity NS), expert iteration solved problems of difficulty ND=6 without gold proofs, while sampling-only search solved 0 at that difficulty. The authors also hand-formalized 327 exercises (miniF2F-curriculum) and, combined with synth-ineq for curriculum learning, achieved 47.3% pass@64 (a=64) on miniF2F-valid and 36.6% on miniF2F-test, at the time exceeding the prior best of Zheng et al. 2021 (23.9%/24.6%), and over 75% pass@64 on mathlib.

## Practical use

Provides methodological details of expert iteration and statement curriculum learning for formal theorem proving, including the proofsize value function design, data deduplication and virtual proof tree construction, lean-gym implementation, and an experimental paradigm using difficulty-controllable synthetic statements to validate curriculum learning—reusable in automated reasoning research design.

## Evidence and limitations

Results are limited to the Lean/mathlib environment of the time and a 774M model; training the θ9full run required roughly 2000 A100-days. The authors state the model struggles to chain more than 2–3 steps of nontrivial reasoning and generates shallow cuts, far from reliably solving Olympiad-level problems; some IMO-adapted problems were formalized as weakened versions; only 100/327 statements in miniF2F-curriculum were solved, indicating insufficient curriculum density; and scaling laws for model size were not systematically studied.

[Source](https://arxiv.org/pdf/2202.01344)
