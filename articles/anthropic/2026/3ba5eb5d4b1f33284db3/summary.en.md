---
article_id: 3ba5eb5d4b1f33284db3
source_content_hash: bc5bfd1103fccfccf94bc70b748ba8e966e3ea6567f5b09911305979fd4519c0
source_summary_hash: 05b5e8c88cd1017af756b1a525d6caef49f13db372815ea305fce41d83deeb3d
generated_at: '2026-12-04T12:17:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: It is built for high-volume, cost-sensitive work such as summaries
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:09+00:00'
  input_hash: d223fe732cf4ff66dd986cf1b47b69acbaae04d21d89c6882f62c3c7224b9d39
---

# Claude Haiku 5.5 Pricing, Capabilities, and Migration Notes

The blog presents Claude Haiku 5.5 (claude-haiku-5-5) as a small model for high-volume, cost-sensitive work such as summaries, classification, database queries, and subagent tasks. For prompts under 100K tokens, input and output cost $0.10 and $0.50 per million tokens respectively; above 100K tokens, they cost $0.50 and $2.50, with an officially reported average running cost about 75% lower than Haiku 4.5. It has a 1M-token context window, output up to 128K tokens, and adaptive thinking with the effort parameter, and was available through the Claude API, Claude Platform on AWS, Amazon Bedrock, Google Cloud, and Microsoft Foundry. Haiku 4.5 code may return 400 errors because of legacy parameters or tools, default adaptive thinking may start responses with thinking blocks, and identical text may consume more tokens.

## Practical use

This supports estimating costs by prompt length and checking thinking behavior, sampling parameters, assistant prefill, computer tools, and token usage before upgrading.

## Evidence and limitations

The cost advantage is an official self-reported average, with no independent evaluation supplied. Manual extended thinking via budget_tokens, temperature, top_p, top_k, and assistant prefill may return 400 errors. computer_20250124 also returns 400 and must be replaced with computer_toolset_20260801 on the Claude API and Google Cloud, or computer_20251124 on Amazon Bedrock.

[Source](https://claude.com/changelog/claude-haiku-5-5)
