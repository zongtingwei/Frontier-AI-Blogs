---
article_id: b50a8c9898f5648bc2c8
source_content_hash: 8dab152a9f4b488b6eaf799374153f6d40f608a4d8432ef722235ef618d2fb0b
source_summary_hash: f559611124e31d85f6c2f9ee91836f86a78ed4010e711058be7ff4fe6da9e145
generated_at: '2026-11-13T15:45:26+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We note that Codex does not guarantee correctness or soundness of any
  solutions produced.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: dac5429ad1732ecba2364e5ed83cd29fad996476a249619f5dfb966fd4897a69
---

# Capability Evaluation and Hazard Analysis for Code-Generating Large Language Models

Using the Codex model and API available at the time, the report proposes evaluating capabilities before analyzing hazards, assessing variable dependencies, temporal reasoning, concurrency, nondeterminism, information-flow constraints, and automated architecture design across different levels of abstraction and complexity in natural-language requirements, rather than judging only code correctness or complexity. Qualitative evaluations found that Codex handled relationships among two or three variables, familiar narrow tasks, and machine-learning boilerplate reasonably well, but struggled with four or more variables, unfamiliar complex requirements, and cross-module architecture; tested concurrency outputs failed to satisfy fairness, atomicity, or synchronization requirements, and outputs could contain syntax errors and undefined objects. The report combines four severity levels and five likelihood levels into a risk index covering bias, insecure code, overreliance, legal liability, and economic and environmental impacts, proposes documentation, access restrictions, output filtering, code analysis, data governance, and long-term model improvements, and emphasizes that expert judgment, prompts, and training distributions affect assessments, mitigation effectiveness remains unverified, and specific applications require ongoing monitoring.

## Practical use

The framework can inform code-model evaluations beyond single-function correctness and help safety, engineering, policy, and legal teams build risk registers. Linking capability gaps to potential harms, controls, and verification requirements can support deployment reviews.

## Evidence and limitations

The findings concern the Codex version studied, not later models, and the capability assessment consists mainly of qualitative observations without generalizable statistical success rates. The hazard list is not exhaustive, quantitative evidence for likelihoods and control effectiveness is limited, and illustrative risk indices are neither validated real-world incident probabilities nor safety guarantees.

[Source](https://arxiv.org/pdf/2207.14157)
