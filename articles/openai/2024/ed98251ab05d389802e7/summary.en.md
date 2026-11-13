---
article_id: ed98251ab05d389802e7
source_content_hash: 2a6981128dca4f1da610981e28c5fd8e30150c567c1fd075a6aaa716892679f0
source_summary_hash: 971ad3eee868d06e889ac732a7bb771d0cc7e4d0955925aa86df69c856b9cfc8
generated_at: '2026-11-13T10:50:51+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: In order to force valid outputs, we constrain our models to only tokens
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:51+00:00'
  input_hash: 2f27f7ba1e243dd40fdc621e3590480e621451a8a5956208455eec6d2338e055
---

# Introducing Structured Outputs in the API

Structured Outputs lets developers pass a JSON Schema via function calling or response format; it combines model training with context-free-grammar-constrained decoding so outputs conform to the specified structure. The official report says gpt-4o-2024-08-06 achieved 100% on its complex structure-following evaluation, and Python and Node SDKs support type conversion and response parsing. It suits information extraction, tool calling, and UI generation, but structural compliance does not imply content correctness.

## Practical use

Helps developers understand how Structured Outputs differs from plain JSON mode and design typed interfaces, validation flows, and handling for refusals or truncated responses.

## Evidence and limitations

The 100% refers to structural conformance on a specific official evaluation. Only a subset of JSON Schema is supported, first-time handling of a new structure adds latency, and refusals, incomplete generations, and parallel function calls still need separate handling.

[Source](https://openai.com/index/introducing-structured-outputs-in-the-api)
