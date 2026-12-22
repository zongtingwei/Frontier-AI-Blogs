---
article_id: 5685e97eef09b169923c
source_content_hash: 2f2fb6fa0c61d033a82fae881fa8510bcf4ec23dc25dbe70d7cec02aed520533
source_summary_hash: 13355097423a0b247d7d1f10c9341ed095f1a60eb94c75a856d22ee05375c95e
generated_at: '2026-12-22T05:58:44+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sonnet 5.6, which is less capable at AI research, does not have this
  classifier
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:59:47+00:00'
  input_hash: 352b8e372ebc73072a41c42cb7f55e91d9f474037440217d52de704e64eb5fed
---

# Claude Opus 5.6 and Claude Sonnet 5.6: Model Capabilities, Benchmarks, and Safety Guardrails

Anthropic's official blog introduces Claude Opus 5.6 and Sonnet 5.6, priced the same as their predecessors. Opus 5.6 shows clear gains in vision, spatial awareness, and complex coding tasks (e.g., 57.6% on FrontierCode 2.0), while Sonnet 5.6 targets high-volume everyday work and becomes the default model on the free tier of claude.ai. Both models deploy cybersecurity, biology, and cryptography classifiers that redirect high-risk requests to older models; the classifier for LLM pretraining research is only on Opus 5.6, while Sonnet 5.6 lacks it and instead restricts pretraining-related knowledge at the training level. Anthropic also delayed Opus 5.6's release to strengthen guardrails after determining it would reach the CB-2 biosecurity threshold without protections.

## Practical use

Useful for understanding both models' capability boundaries, benchmark comparisons, pricing, and safety classifier coverage; developers can use it to choose models, anticipate which requests will be redirected, and consult the system cards for full safety testing details.

## Evidence and limitations

Performance figures are vendor-reported benchmarks and internal evaluations; RoboDojo Sim was run by Anthropic itself, CVE Rediscovery was an internal evaluation with cybersecurity and biology guardrails disabled, and costs are token-count-based estimates. Customer feedback comes from early testers, partly on internal benchmarks, and guardrail false-refusal rates were measured only over the testing period, so none of this equals independent validation or real production results.

[Source](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
