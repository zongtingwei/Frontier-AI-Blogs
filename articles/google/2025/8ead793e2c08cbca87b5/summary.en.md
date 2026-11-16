---
article_id: 8ead793e2c08cbca87b5
source_content_hash: 340389918b72a3e7dffce172dbb4bd37d7f2c5ac47e1960aca2afbe6c9a09e0e
source_summary_hash: d8319a3f1298fafd8c09c9f83e85fceb928089c419f84ba770c9bbb39fe504d0
generated_at: '2026-11-16T11:21:53+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the API now preserves the same order as the ordering of keys in the
  schema.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:54+00:00'
  input_hash: 7765fbfaaf5d1bf8c8bdf8bf0957fda109df01ab47d1b11bbd4914d18cd1d955
---

# Gemini API expands JSON Schema support and property ordering for Structured Outputs

The blog announced expanded JSON Schema support for all actively supported Gemini models at the time, enabling Pydantic and Zod to work directly with the API and adding support for unions, recursive references, numeric bounds, null values and tuple-like arrays. Gemini 2.5 and later models also preserved the schema's key order in their outputs, including through the OpenAI compatibility API; partner examples covered brand-attribute extraction and automated assistant configuration in multistage model pipelines.

## Practical use

Offers interface-design guidance for data extraction, database population and structured data exchange between agents, with an example of defining and validating outputs using Pydantic.

## Evidence and limitations

Schema conformity does not establish factual correctness. The article provides no comprehensive JSON Schema compatibility testing, and partner descriptions of reliability and cost benefits lack quantified comparative results.

[Source](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-structured-outputs)
