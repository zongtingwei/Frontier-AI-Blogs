---
article_id: 80bedfc9d0a860b1df83
source_content_hash: a5ffd92bc98a9d9d0e5ec6acc22406364510ff04d70cf1dc868e11bc2b6f1d79
source_summary_hash: cb4a8fe0f738366e9446d4106086b2256c78bb6e6018fd0fe84c65e368c44aa5
generated_at: '2026-11-13T15:24:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: training SAEs on the mean hidden state across a token span rather than
  on individual token activations
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: f2e451323bfb4c665d259ce4ef23f2202193b27bed9fb4a1468603c794f4d547
---

# Turn-Averaged SAEs for Feature Discovery and Long-Context Attribution: Technical Report

The report proposes training sparse autoencoders (SAEs) on the mean hidden state over a span, such as a Human/Assistant conversation turn, instead of individual token activations, retaining standard reconstruction loss without architectural changes; experiments use Qwen-2.5-7B-Instruct (d_model=3,584), LMSYS-Chat-1M, and BatchTopK (d_sae=32,768, k=128), and compare a decoupled hybrid with separate mean and residual SAEs against a nested hybrid that jointly learns turn-level and token-level features in one SAE using a Matryoshka-style loss. The nested model achieves turn-level nMSE=0.116 and per-token nMSE=0.167, close to the pure per-token SAE's 0.162, whereas encoding mean activations with a per-token SAE yields 0.355, indicating an out-of-distribution mean signal; Sonnet 4.6 evaluations on 2,000 held-out turns show opposite rankings for discrimination and coverage, with max-pooled per-token features best at 10-turn matching (95.0%) and turn-averaged features best at coverage (87.9% average pairwise win rate, 2.03 average rank in five-way ranking, and embedding similarity 0.663 at k=3). Turn-averaged attribution graphs reduce nodes from one per token per layer to one per turn per layer—approximately 128K to 5K nodes for a 10-turn, 250-token conversation—and 36,000 intervention experiments validate edge weights with approximately 100% average sign agreement across graphs and a minimum of 95%; the nested model scores highest on completeness and replacement sufficiency, outperforming post hoc aggregation of per-token features, while case studies trace a 14-turn conversation's deterioration from refusal to repetitive output and demonstrate unsupervised discovery of persona-related features such as evil, hallucination, and sycophancy using contrasting prompts.

## Practical use

Turn-averaged SAEs provide a simple, computationally manageable approach to long-context and multi-turn interpretability, shifting analysis from tokens to turns or arbitrary spans without changing the architecture and taking approximately 1.5 hours on 4×H100 GPUs for one training epoch; the nested architecture offers a reference for retaining turn-level and token-level features in one model. The report also provides reusable discrimination and coverage evaluations, attribution-edge formulas, and intervention-validation procedures.

## Evidence and limitations

The experiments are much smaller than production settings, covering only a 7B model, SAE width 32,768, and LMSYS-Chat-1M training data, without validation on frontier models or wider SAEs; evaluation relies throughout on LLMs, with Claude generating feature descriptions, structured summaries, and judgments, prompt-sensitive discrimination that becomes nearly random with Sonnet assistant prefill, unequal automatic-explanation prompting conditions for turn-averaged and per-token features, and no LLM-independent ground-truth benchmark. Qualitative evidence consists of a few manually selected feature-discovery examples, two long documents, and one conversation's attribution subgraph; intervention Spearman/Pearson correlations decline with conversation length, as expected from a first-order approximation, and nested per-token reconstruction is slightly worse than the pure per-token SAE (0.167 versus 0.162).

[Source](https://arxiv.org/pdf/2606.28548)
