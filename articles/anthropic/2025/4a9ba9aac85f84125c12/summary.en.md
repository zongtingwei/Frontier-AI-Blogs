---
article_id: 4a9ba9aac85f84125c12
source_content_hash: e6b0ef0a63d9d28448990bc8491d599cfd4d650d39006164296b3afb66bb4ade
source_summary_hash: 36577b49f9c8e071228fa853931a29c14de4fda87033d686ca7aa11f2f729241
generated_at: '2026-11-13T10:49:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'Structured outputs can be used two ways: with JSON or tools.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:09+00:00'
  input_hash: a53c526f8576bfe6f6084ac3609a7b00c5fa0234956b532d6b42fbc42654a99d
---

# Structured outputs on the Claude Developer Platform

The article introduces Claude structured outputs, which constrain response formats via a predefined JSON Schema or tool specification, aiming to reduce data-parsing errors, tool-call failures, and retries for data extraction, multi-agent communication, and complex search. The initial beta supported Sonnet 4.5 and Opus 4.1; a later update in the article states that by February 2026 GA support covered Sonnet 4.5, Opus 4.5, and Haiku 4.5 on the Claude Developer Platform and Amazon Bedrock, with expanded complex-schema support.

## Practical use

Useful for understanding the two integration approaches—JSON output and tool parameter constraints—and for reducing format validation and retry overhead in applications that depend on stable data formats.

## Evidence and limitations

Conformance to a schema does not mean the content is factually correct or that tool execution succeeds; claims about unchanged performance and workflow reliability come from the vendor and customers, with no quantitative tests in the article. Supported model scope should be read per the updates at different times.

[Source](https://claude.com/resources/articles/structured-outputs-on-the-claude-developer-platform)
