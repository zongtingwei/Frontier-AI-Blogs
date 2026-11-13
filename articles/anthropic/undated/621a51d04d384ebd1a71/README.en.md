# How Semgrep delivers AI-powered code security with Claude in Amazon Bedrock

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Semgrep combines deterministic code scanning with Claude's contextual analysis through Amazon Bedrock to support false positive filtering, fix suggestions, and component classification, selecting models via task-specific evaluations. The company reports 20% of security findings are flagged as ignorable, with agreement rates of 92% from users and 96% from security researchers; in two internal evaluations, Claude improved on the previously used GPT-4o by 16% and 17%. The article also covers an open-source MCP tool letting assistants call the scanner to check generated code.

## Practical use

Gives appsec teams a reference for combining static analysis with language models: building task evaluations from pre-classified alerts, incorporating project context, and empirically testing how thinking budget affects false positive judgments.

## Evidence and limitations

Improvement figures come from internal company evaluations without full disclosure of metric definitions, sample composition, or statistical uncertainty. Agreement rates are not security guarantees, and the feature set is not driven by Claude alone.

[Source](https://claude.com/customers/semgrep)
