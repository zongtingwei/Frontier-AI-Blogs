---
article_id: 1f0252bf99a87e8b1408
source_content_hash: 269e98cf1d4e02a95ece69a07f846082c3b8b93229af0d0e9050fccc08df01fe
source_summary_hash: 22e93e9e60ed6d200f8ece15945cbb050a87901e01b831fa170d1927b4347dcd
generated_at: '2026-11-13T10:52:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Across Rowan’s beta, the team has seen near-zero hallucinations.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:02+00:00'
  input_hash: 38bc1e8f2d3c40ce927231609a1514ba1117f6092d7064501300f76ee57c4cc0
---

# How Rocket Money built its personal finance agent with Claude

The article describes Rowan, Rocket Money's SMS finance assistant: requests are first routed by a classifier to single-responsibility subagents, routine operations are hardened into deterministic code, and the agent repairs flows when website changes break them. The system supports evaluation and debugging through structured outputs, execution result classification, and call tracing. The team reports near-zero hallucinations during testing and roughly an 11x increase in monthly code commits; at publication the product was beginning a phased private rollout.

## Practical use

An architecture reference for agents requiring reliable execution: narrow each task's scope, combine code with models, verify actions completed, and localize errors to specific classifiers or calls.

## Evidence and limitations

Near-zero hallucinations is the team's observation from testing, with no sample size or independent evaluation disclosed, and is not a guarantee of 100% correct financial operations; commit growth does not directly translate into proportional code quality or productivity gains.

[Source](https://claude.com/customers/rocket-money)
