---
article_id: 317c602c9ad5d59661ec
source_content_hash: d2f8d5b70875c8d069b1c60aff04f6694198c8587440eb4518677443c0c42fcf
source_summary_hash: 139e2ebdddefb88d1844d57091b19686f466a615f9e3cb9225ecf401af8140db
generated_at: '2026-12-13T12:43:11+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: After we integrated everything into one tool all the engineers use,
  the time dropped.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:34+00:00'
  input_hash: f2732c9dfe7801a0a01c35d604076f2ecc30cc442ba3da80b1132cdfc85bf8a6
---

# Inside Delight.ai's AI/ML team: Building internal tools with Claude Code

An Anthropic customer case study interviewing Clara Park, an AI/ML engineer at Sendbird, about how the team uses Claude Code to build internal tools. They built a conversation debugger and regression-testing tool for large-scale pre-launch testing of customer-service AI agents; the cycle for fixing production issues reportedly shortened from about a week to one to two days, and weekly PRs created/merged roughly doubled from ~700/600 to ~1.6K/1.3K. The agents run on a multi-model architecture with model selection via an internal test set, use Claude Opus to analyze production sessions, cluster issues, and generate fix suggestions, and the infrastructure dual-routes between Amazon Bedrock and Anthropic's direct API, with an internal agent allocating requests by latency and error rate.

## Practical use

Shows how a customer-service AI team builds debugging and regression-testing workflows with Claude Code, selects models by task-specific criteria, and uses dual routing for reliability, offering reference ideas for building internal test sets and multi-step analysis pipelines.

## Evidence and limitations

The figures are company-reported (from an interview) and not independently verified; the efficiency gains correlate with broader team changes and may not be fully attributable to Claude Code. The case targets a specific customer-service scenario, and the tools and architecture may not transfer to other businesses.

[Source](https://claude.com/customers/delightai-qa)
