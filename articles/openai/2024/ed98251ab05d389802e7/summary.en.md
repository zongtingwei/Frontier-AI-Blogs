---
article_id: ed98251ab05d389802e7
source_content_hash: 19440f6f8ba3fff916c1f71bf00fb5e54853d8d593fcb08a027b56e419b0dd4c
source_summary_hash: 8408d47d699b1d57da3f1055f02e4df79a9a5c3efb45cac76759c0248d8a70ff
generated_at: '2026-12-21T01:48:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: model outputs now reliably adhere to developer-supplied JSON Schemas
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-21T01:48:57+00:00'
  input_hash: 8f07a213257e5a935f0b8d3e562af034d498d52fe460560f85d5cd48c71b8092
---

# Introducing Structured Outputs in the API

OpenAI announced Structured Outputs, ensuring model outputs exactly match developer-supplied JSON Schemas. It can be enabled by setting strict: true in function definitions (for tool-calling models from gpt-4-0613 onward) or via the json_schema option in the response_format parameter (gpt-4o-2024-08-06 and gpt-4o-mini). It uses constrained decoding, converting the JSON Schema into a context-free grammar and dynamically masking invalid tokens during sampling; with model training, gpt-4o-2024-08-06 scored 100% on OpenAI's complex JSON Schema adherence eval (versus below 40% for gpt-4-0613). The Python and Node SDKs offer native support (Pydantic/Zod), and a new refusal field detects when the model declines unsafe requests.

## Practical use

Developers can reliably extract structured data from unstructured input (e.g., to-dos and deadlines from meeting notes), build function-calling workflows, dynamically generate UIs from user intent, and separate final answers from reasoning. Understanding CFG-based constrained decoding explains first-request latency (typically under 10 seconds for schema processing, up to a minute for complex schemas) and caching behavior.

## Evidence and limitations

This reflects the feature's state at publication and may not hold today. It supports only a subset of JSON Schema, is incompatible with parallel function calls (parallel_tool_calls: false), does not prevent errors in the content of JSON values (e.g., wrong math steps), fails to match the schema when generation hits max_tokens or the model refuses, the 100% reliability claim comes from OpenAI's own evals rather than third-party testing, and JSON Schemas do not qualify for Zero Data Retention (ZDR).

[Source](https://openai.com/index/introducing-structured-outputs-in-the-api)
