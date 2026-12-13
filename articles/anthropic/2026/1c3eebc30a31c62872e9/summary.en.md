---
article_id: 1c3eebc30a31c62872e9
source_content_hash: 77fc78a3ac94e3b0af1ce9f10b43a1b49391bc6d489c7fb9d9602c9e02045b89
source_summary_hash: 26e59290071f44041654e0439c8e7283ba4854d78d7054a957bbfbd2072342ae
generated_at: '2026-12-13T12:40:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Conductor cut initial deployment time roughly in half
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:01+00:00'
  input_hash: b08c3a86601345742f800ce302fa3b4c38be2b1b7e00f6692bebcb4276ba64f7
---

# How Cresta turned CX expertise into an agent builder on the Claude Agent SDK

The article describes how Cresta built Conductor, a meta-agent powered by Claude Sonnet and Claude Opus that uses natural language to help teams build and improve customer service AI agents. Conductor gathers context, calls tools, writes and runs code, and leverages Cresta's conversation data and CX expertise to decide which workflows need deterministic rules versus flexible handling. Cresta reports that Conductor cut initial deployment time roughly in half in early use cases, and evaluates it on a fixed set of build tasks (creating agents, writing test cases, modifying existing agents, root cause analysis) across four dimensions—results, execution paths, quality, and resource consumption—rerunning the same evaluations when new models are released.

## Practical use

Shows how to layer domain knowledge and an evaluation framework on top of a general agent SDK to build production-grade agent development tools. Its evaluation framework (results, execution paths, quality, resource consumption) and practices like "initial builds are ~20% of effort, testing and optimization the remaining 80%" offer reference points for teams building and iterating on agent tools.

## Evidence and limitations

All figures are self-reported by Cresta: the halved deployment time is based only on early use cases with no independent verification, and revenue and customer information come from the company itself. The article appears on an Anthropic resources page, making it a case study rather than a third-party evaluation.

[Source](https://claude.com/resources/articles/how-cresta-turned-cx-expertise-into-an-agent-builder-on-the-claude-agent-sdk)
