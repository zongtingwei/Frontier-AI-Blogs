# Box builds document creation into its AI agent with Claude

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Box describes how its Box Agent uses Anthropic's Skills API for document generation, avoiding building its own distributed code execution environment. The team added only two new data paths (file upload and download) to its existing LLM production gateway, routing requests by difficulty: Sonnet handles request parsing and Box content retrieval, while Opus is mostly used for file generation. Box says it shipped a customer-facing feature in about a month, with internal tests showing a contract's governing jurisdiction changed from New York to California with full text output in roughly 2 minutes, and the same source material can produce slides, spreadsheets, or briefs.

## Practical use

Shows an enterprise AI integration pattern: reusing generic document-generation capability via prebuilt Skills, minimizing new data paths to simplify security review, and distributing work across Claude models by task difficulty—useful when adding document generation to enterprise content platforms.

## Evidence and limitations

The case study is a joint official release from Box and Anthropic; efficiency and timing figures (e.g., 2-minute contract edit, ~1-month launch) are vendor-reported from limited internal tests, not independently verified. Capability descriptions reflect the situation at blog publication time.

[Source](https://claude.com/customers/box)
