---
article_id: 33c1c24c3252934a0087
source_content_hash: 594eea0450b530d4a2a8125813c4390bcd9acd7c0082ccb247ec6eb8da55ed49
source_summary_hash: 7b48d0d8bbc95cec7f0a75e8c61d7b38ead8eb84c5ec8365edc52a587ab88aba
generated_at: '2026-12-13T12:43:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Box went from concept to customer-facing document creation capability
  in about a month
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:32+00:00'
  input_hash: d019958d053ba71806d03e1cc31ed861c27f15468d003181e8f52063ebea743a
---

# Box builds document creation into its AI agent with Claude

Box describes how its Box Agent uses Anthropic's Skills API for document generation, avoiding building its own distributed code execution environment. The team added only two new data paths (file upload and download) to its existing LLM production gateway, routing requests by difficulty: Sonnet handles request parsing and Box content retrieval, while Opus is mostly used for file generation. Box says it shipped a customer-facing feature in about a month, with internal tests showing a contract's governing jurisdiction changed from New York to California with full text output in roughly 2 minutes, and the same source material can produce slides, spreadsheets, or briefs.

## Practical use

Shows an enterprise AI integration pattern: reusing generic document-generation capability via prebuilt Skills, minimizing new data paths to simplify security review, and distributing work across Claude models by task difficulty—useful when adding document generation to enterprise content platforms.

## Evidence and limitations

The case study is a joint official release from Box and Anthropic; efficiency and timing figures (e.g., 2-minute contract edit, ~1-month launch) are vendor-reported from limited internal tests, not independently verified. Capability descriptions reflect the situation at blog publication time.

[Source](https://claude.com/customers/box)
