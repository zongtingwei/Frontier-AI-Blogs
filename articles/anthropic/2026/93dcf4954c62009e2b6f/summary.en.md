---
article_id: 93dcf4954c62009e2b6f
source_content_hash: b1a044a28eaadf7ee31281f77988a37b90718675bcf4131982e85b596ce2040d
source_summary_hash: 600b0f77c34e816bc2d438124df0f87e16cfb23d0a15a801655623c67ede0776
generated_at: '2026-11-13T15:23:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Working from it, and without human input into any design decision,
  Claude Opus 4.8
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:13+00:00'
  input_hash: 8683805038817399211078561dee7ee97e1e20a9d6e212fae09c7278a94c10a3
---

# Autonomous de novo Protein Binder Design with Claude: Technical Report

Using a fixed protocol prompt of approximately 16,000 words, Claude Opus 4.8 and Mythos Preview autonomously researched targets, selected epitopes, installed and ran open-source structure-generation, sequence-design, and cofolding-prediction tools, optimized candidates, and submitted 30 ranked designs per target during 24–48-hour tasks; humans only selected targets, provided time-limited cloud GPU budgets, ordered synthesis, and interpreted data, without intervening in individual design decisions. Two independent CROs measured binding using different expression and SPR formats, with labels integrated under blinding: after mature GDF-8 was excluded because of aggregation, 354 of 1,320 designs across 15 targets bound, a 26.8% hit rate, with binders for 14 targets and a pooled 49% hit rate for each task's top-ranked design; 194 binders had KD below 100 nM and 90 below 10 nM. For RBX1, 28 of 90 designs bound, and same-plate retesting measured 3.9 nM for the best design versus 45 nM for the competition-winning entry; Mythos Preview achieved a 35.1% hit rate in single-target tasks versus 26.7% in multitarget tasks, but single-target tasks also received more compute per target, preventing separation of focus, budget, and model effects.

## Practical use

The report helps assess whether AI agents can organize protein design end to end, providing public prompts, design provenance records, cofolding predictions, and raw binding data from both CROs for protocol replication and comparisons of candidate screening and ranking. Released materials cover all 1,440 designs, including the 1,320 with reliable measurements.

## Evidence and limitations

Evidence is limited to in vitro binding: no experimental structures were determined for any design or complex, no activity, function, or efficacy was tested, and all binding poses are predictions; affinities for five oligomeric targets are apparent values affected by avidity. Most combinations of model, task format, and target were run only once, confounding run variability with model differences; the competition comparison is not a controlled benchmark and some competition materials were in the design corpus, while MBP yielded 0/90 binders and BBF-14 only 3/90, failures that high cofolding scores did not identify in advance.

[Source](https://www-cdn.anthropic.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf)
