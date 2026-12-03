---
article_id: fb38dfafd80a435f42a8
source_content_hash: edff3dc92b89b2a7f0e05b8e5af43fad87aa31c5018771010aa429d03dc2a85a
source_summary_hash: f0cecb4ffbad4529d2cb5047a1d8e8b560c2d606755b845fd8a40020967673c8
generated_at: '2026-12-03T01:54:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: focused on identifying AI abuse and safety risks across our products
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T01:55:41+00:00'
  input_hash: b726bb5966b56a5dc7bcad840f28566d6f1bb5147d78bc5e389902719a855b2b
---

# Introducing the OpenAI Safety Bug Bounty program

OpenAI announced a public Safety Bug Bounty program focused on identifying AI abuse and safety risks across its products, complementing its existing Security Bug Bounty program. The scope covers agentic risks (such as third-party prompt injection and data exfiltration, requiring at least 50% reproducibility), MCP-related risks, leakage of inference-related proprietary information, and account and platform integrity bypasses. Jailbreaks themselves are out of scope, but OpenAI will occasionally run private bounty campaigns targeting specific harm categories such as Biorisk.

## Practical use

Readers learn the program's specific reporting scope, judging criteria (e.g., prompt injections require 50%+ reproducibility), and exclusions, helping security researchers decide which findings are submittable and how to apply to participate.

## Evidence and limitations

The content is an official program announcement describing only scope and submission rules; it includes no discovered vulnerabilities, reward amounts, or actual results. Generic content-policy bypasses outside scope are not accepted.

[Source](https://openai.com/index/safety-bug-bounty)
