---
article_id: ee7d788615a17e3a9e9f
source_content_hash: 6a55dd1794613cec4fe8905ecc058ea710f963e58f11c6bde0f1e53b950c61f9
source_summary_hash: e2f165d355cf09e4f71695283cda33f389f7bf025cb49d001df91f16549761da
generated_at: '2026-12-04T12:17:31+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Pricing is unchanged at $5 per million input tokens and $25 per million
  output tokens.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:31+00:00'
  input_hash: e09a5e5b8fb0a200240d274d15d715f10204f1a52939dfd770fea133f6f2c427
---

# Claude Opus 4.8 Release and Developer Parameter Changes

The post describes Claude Opus 4.8 (claude-opus-4-8) as improving on Opus 4.7 in coding, reasoning, agentic skills, and practical knowledge work, with pricing unchanged at $5 per million input tokens and $25 per million output tokens. Default context is 1M tokens on the Claude API, Amazon Bedrock, and Google Cloud, and 200K on Microsoft Foundry, with up to 128K output tokens; effort defaults to high, and the minimum cacheable prompt length falls to 1,024 tokens. Claude.ai and Cowork add an effort control for all plans, while non-default temperature, top_p, or top_k values still return a 400 error.

## Practical use

Developers can use these specifications to estimate costs and context or output capacity and adjust caching, effort, and sampling settings.

## Evidence and limitations

The capability improvements are qualitative release claims with no evaluation results in the post. Context limits vary by platform, and non-default sampling parameters produce an error.

[Source](https://claude.com/changelog/claude-opus-4-8)
