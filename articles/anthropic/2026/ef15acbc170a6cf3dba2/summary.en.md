---
article_id: ef15acbc170a6cf3dba2
source_content_hash: b71a2fb17b4c36f651b8b9c4f66c0e71396e40910fd438cca1fa9f21f69a110b
source_summary_hash: 20d28207cefa76b82f3e09e427b1c4d03c494271c9e166a141730f9cf49d81cb
generated_at: '2026-12-04T12:17:07+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: At $5 per million input tokens and $25 per million output tokens
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:07+00:00'
  input_hash: a36c9a28039af16ff2149042f1327a4e4c600b334b13a60901fa390b3fa370cb
---

# Claude Opus 5 pricing, model controls, and API changes

The changelog describes Claude Opus 5 as approaching Claude Fable 5's frontier intelligence at half the price, costing $5 per million input tokens and $25 per million output tokens, the same as Opus 4.8. It became the default on Claude Max and the strongest model on Claude Pro. Its default and maximum context window is 1M tokens, with up to 128K output tokens. Thinking is enabled by default and can be disabled only through effort high; disabling it at xhigh or max returns a 400 error and breaks code written for Opus 4.8. The five effort levels are low, medium, high, xhigh, and max.

## Practical use

Developers can use these details to assess cost, context and output capacity, check effort and thinking settings, and migrate older code affected by the 400 error.

## Evidence and limitations

The intelligence comparison is an official product description rather than an independent evaluation supplied in the changelog. Pricing, subscription status, and availability through the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry reflect the announcement at that time.

[Source](https://claude.com/changelog/claude-opus-5)
