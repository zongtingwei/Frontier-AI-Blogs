---
article_id: 61c18e15a92395ca52e6
source_content_hash: 326d5610eaafff06d46a38d91ca4335da1e34ccf6da106734bb071b6955064ec
source_summary_hash: 2974e6a774d18360ab986b1eae286afb0b1d5344be2860ebd86917ed3ac4b915
generated_at: '2026-11-13T15:25:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We took a random sample of 998,481 tool calls from our public API between
  January 19,
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:37:02+00:00'
  input_hash: c4971becc348bf9040ee9dfda3ae4a4f4b6fe3fd7ef8427e3aaf6c3fe36f64fc
---

# Appendix to Measuring AI Agent Autonomy in Practice: Classification Methods and Human Validation

This appendix supplies sampling, prompting, and validation details for “Measuring AI agent autonomy in practice”: the public API analysis randomly sampled 998,481 tool calls from January 19 to February 2, 2026, using claude-sonnet-4-5-20250929 at temperature 0.2 to classify goal complexity, environment, impact, human involvement, autonomy, reversibility, risk, safeguards, and architecture. Across 1,400 internal human reviews of 200 distinct tool calls, accuracy was 99.0% for risk, autonomy, and goal domain, 77.5% for human involvement, and 88.0% for goal complexity, which was used only as a comparative measure. Claude Code separately sampled 500,000 interruptions, user questions, and sessions each; review of 201 employee sessions found 97.5% agreement on stopping reasons (195/200) and 98.5% on goal complexity, while other duration, auto-approval, and interruption-rate measures came from telemetry, with some internal analysis methods undisclosed.

## Practical use

The appendix supports reproducing or auditing agent telemetry classifications and designing annotation workflows for autonomy, risk, and human oversight. Its dimension-specific validation results help distinguish metrics suitable for quantitative reporting from those suitable only for comparison.

## Evidence and limitations

The sample excludes customers with zero-day retention or restrictions on aggregate analysis and therefore does not represent all deployments; tool-call validation lacked independently established gold labels and favored internal software-engineering data with low risk and explicit safeguards, while human involvement was overestimated and high confidence did not guarantee correct classification. Rare Claude Code stopping categories had few examples, and calculation details for some internal metrics were not disclosed.

[Source](https://www-cdn.anthropic.com/files/4zrzovbb/website/55e4d2de6eb39b3a9259c3f74843f86b1a12e265.pdf)
