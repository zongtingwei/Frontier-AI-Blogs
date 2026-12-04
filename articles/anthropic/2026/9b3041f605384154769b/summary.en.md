---
article_id: 9b3041f605384154769b
source_content_hash: f934b242ec7292ff388dd742307f0d3421556de887356fff53f9a0c71bf58fbb
source_summary_hash: ae3c964fd24749f46cfb0d6ace90a00843a6462df4d1fb559a8b2a980f26cd9b
generated_at: '2026-12-04T12:17:02+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: generates output more than 30% faster, and costs up to 30% less
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:02+00:00'
  input_hash: e7cd35e4b6513fb754e15ba32653a9199b57a8ad5c23363f3083db6c04d9f14b
---

# Claude Sonnet 5.5 Launch Details and API Changes

The post positioned Claude Sonnet 5.5, the second Claude 5.5-family model, as a faster, lower-cost complement to Claude Opus 5.5. Anthropic reported a clear upgrade over Sonnet 5, output generation more than 30% faster, and up to 30% lower cost for most work at the same listed price of $2/$10 per million tokens, with cache reads at $0.20. It was described as strongest for well-scoped everyday tasks, bug fixing, and polished documents, slides, and spreadsheets, and as the first Sonnet to launch with cyber safeguards and fallbacks like those for Anthropic's most capable models; availability included the Claude API, Amazon Bedrock, Claude Platform on AWS, Google Cloud, and Microsoft Foundry.

## Practical use

To disable up-front thinking at high effort or below, API users must send `thinking: {"type": "between_tools"}` rather than `disabled`. `tool_choice` values `any` and `tool` return a 400 error, and thinking blocks can only be sent back by the account that produced them or a linked account.

## Evidence and limitations

The speed and cost figures are Anthropic's own claims, qualified by “most work” and “up to.” No benchmark tasks, measurement methodology, or independent replication were supplied, so they are not guarantees for every workload.

[Source](https://claude.com/changelog/claude-sonnet-5-5)
