---
article_id: a9c488820a62ac4adcd9
source_content_hash: 0b8adfd33a907e0350f856ad62142a61b68594806ff1bf846b77b322cdea14f3
source_summary_hash: c2d3e1c6b7f410d4668e1aa9e1130099664c638aba8595bd46a27517e632c6f2
generated_at: '2026-12-31T05:26:58+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: start a development server for a pull request, resize the browser to
  an iPhone-sized viewport
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:27:51+00:00'
  input_hash: 1ba315621ffd3573f0a9bda95789ca07ebacead84c55589209e3d354387b4fcf
---

# Greptile takes bug detection beyond code review with GPT-6 Astra

The post describes how Greptile uses GPT-6 Astra's computer-use capabilities to automate testing of pull requests: it starts a development server, resizes the browser to an iPhone-sized viewport, and simulates user actions, leveraging the model's visual understanding to catch issues that are hard to spot from code alone, such as a button disappearing. The company also exposes its Knowledge Base documentation to Codex via an MCP server so generated code follows customers' existing patterns. The team measures effectiveness by how often AI-generated code gets reverted, and reports that providing context reduced reverts and saved inference costs.

## Practical use

Shows a concrete workflow for automated testing of an application's actual behavior beyond code review, plus a way to feed internal code documentation into Codex via MCP to reduce rework — useful for teams building code review and QA tools.

## Evidence and limitations

The revert-rate reduction is Greptile's self-reported result, with no specific numbers or controlled experiments provided; the Daybreak and Ultrafast sections are subjective descriptions lacking technical detail and third-party verification.

[Source](https://openai.com/index/greptile-code-review-codex-astra)
