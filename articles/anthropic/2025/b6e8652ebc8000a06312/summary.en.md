---
article_id: b6e8652ebc8000a06312
source_content_hash: b85a025477586dd641a646e82ae4e8b6866703d7e784da5122465e307ab2c0b0
source_summary_hash: 3a6f76a0db097e40a200afc7c26f4d8162352ea621a37a34296a80503cbf6a6e
generated_at: '2026-11-13T10:53:55+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Claude can now provide detailed references to the exact sentences and
  passages it uses
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:08+00:00'
  input_hash: 76b02ea3588f4a5dcbedba13e4614dfd91365ce578488666d5c6a61b4e10fd04
---

# Introducing Citations on the Anthropic API

Citations splits user-provided PDFs or plain text into sentences (with custom chunking allowed) so Claude's answers can reference specific source passages, integrated into the Messages API. Anthropic's internal evaluation claims up to a 15% improvement in citation recall accuracy, and customer cases report fewer sourcing and formatting errors. Document processing is billed as input, while cited source text returned in answers incurs no output token charges.

## Practical use

Provides a source-attribution solution for document summarization, cross-document Q&A, and customer service systems, reducing work on hand-built citation prompting and format maintenance.

## Evidence and limitations

The internal evaluation lacks full methodology details, and customers' zero-error reports apply only to their applications and do not prove answers are generally hallucination-free. A citation pointing to source text does not guarantee the source is true or the inference valid; model support and pricing were current at the time of writing.

[Source](https://claude.com/resources/articles/introducing-citations-api)
