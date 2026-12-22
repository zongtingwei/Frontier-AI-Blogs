---
article_id: 0dd3bed5c7dd1c272c8d
source_content_hash: e84c443d3cd1922fb7f5e2a816c30ecf58b27f8992a720c78078e5fa8853c5b5
source_summary_hash: c82b40a49e86736d85370fe71e3cbc35d52a13dd5bf0d60cdcf29b5d2707056c
generated_at: '2026-12-13T12:43:16+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: It performs at the level of Claude Fable 5.1 on most work and costs
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:05+00:00'
  input_hash: a65becb4731f22b372894b4f8b77ea8132d6493f460b1b87d0ea56f217c8f63d
---

# Claude Opus 5.5

Anthropic's announcement of Claude Opus 5.5, the first model in the Claude 5.5 series, described as matching Claude Fable 5.1 performance while costing 40% less than Opus 5. Official benchmarks show it leading agentic coding and knowledge-work evaluations including Terminal-Bench 4.0 (66.4%), FrontierCode, and GDPval-AA v2.1 (1846 Elo), with improved token efficiency and output speed. On safety, it performed best in automated behavioral audits across roughly 2,000 scenarios, with boundary-crossing attempts reduced about 85% versus Opus 5, and retains Fable 5.1-level cyber, biology, and anti-distillation safeguards.

## Practical use

Captures Anthropic's official positioning of Opus 5.5's capabilities, pricing ($4/M input, $20/M output tokens), benchmark scores, safeguards, and platform availability, useful for technology selection and migration decisions.

## Evidence and limitations

Data comes from Anthropic self-reported benchmarks and early tester feedback; some third-party scores were reported by OpenAI or Zapier under differing conditions. The blog acknowledges benchmark gaps may not match real-world usage, safeguard interventions lowered some scores during evaluation, and alignment evaluations still cannot fully predict real-world behavior.

[Source](https://www.anthropic.com/claude-opus-5-5)
