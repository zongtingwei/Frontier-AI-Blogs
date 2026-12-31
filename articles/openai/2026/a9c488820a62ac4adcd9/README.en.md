# Greptile takes bug detection beyond code review with GPT-6 Astra

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-26

The post describes how Greptile uses GPT-6 Astra's computer-use capabilities to automate testing of pull requests: it starts a development server, resizes the browser to an iPhone-sized viewport, and simulates user actions, leveraging the model's visual understanding to catch issues that are hard to spot from code alone, such as a button disappearing. The company also exposes its Knowledge Base documentation to Codex via an MCP server so generated code follows customers' existing patterns. The team measures effectiveness by how often AI-generated code gets reverted, and reports that providing context reduced reverts and saved inference costs.

## Practical use

Shows a concrete workflow for automated testing of an application's actual behavior beyond code review, plus a way to feed internal code documentation into Codex via MCP to reduce rework — useful for teams building code review and QA tools.

## Evidence and limitations

The revert-rate reduction is Greptile's self-reported result, with no specific numbers or controlled experiments provided; the Daybreak and Ultrafast sections are subjective descriptions lacking technical detail and third-party verification.

[Source](https://openai.com/index/greptile-code-review-codex-astra)
