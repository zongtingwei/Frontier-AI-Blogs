# Claude Opus 5.6 and Claude Sonnet 5.6: Model Capabilities, Benchmarks, and Safety Guardrails

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Anthropic's official blog introduces Claude Opus 5.6 and Sonnet 5.6, priced the same as their predecessors. Opus 5.6 shows clear gains in vision, spatial awareness, and complex coding tasks (e.g., 57.6% on FrontierCode 2.0), while Sonnet 5.6 targets high-volume everyday work and becomes the default model on the free tier of claude.ai. Both models deploy cybersecurity, biology, and cryptography classifiers that redirect high-risk requests to older models; the classifier for LLM pretraining research is only on Opus 5.6, while Sonnet 5.6 lacks it and instead restricts pretraining-related knowledge at the training level. Anthropic also delayed Opus 5.6's release to strengthen guardrails after determining it would reach the CB-2 biosecurity threshold without protections.

## Practical use

Useful for understanding both models' capability boundaries, benchmark comparisons, pricing, and safety classifier coverage; developers can use it to choose models, anticipate which requests will be redirected, and consult the system cards for full safety testing details.

## Evidence and limitations

Performance figures are vendor-reported benchmarks and internal evaluations; RoboDojo Sim was run by Anthropic itself, CVE Rediscovery was an internal evaluation with cybersecurity and biology guardrails disabled, and costs are token-count-based estimates. Customer feedback comes from early testers, partly on internal benchmarks, and guardrail false-refusal rates were measured only over the testing period, so none of this equals independent validation or real production results.

[Source](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
