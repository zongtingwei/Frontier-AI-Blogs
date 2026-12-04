---
article_id: 9d6e77a7b0534579353a
source_content_hash: 6e57ac220acaf84d2fb64056be8c3699866b8efe2b56248e00fa4289dc847115
source_summary_hash: 1ac38f84c0ed81420181ea4f0affb0cb4268346868bfae0b670cbb155b7f07d1
generated_at: '2026-12-04T12:17:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: which tells you how many of the billed output tokens were
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:25+00:00'
  input_hash: 900de0e0174e2c3e19249a9ad75476be8a8ce1663c1a7d66ca58d3a2be71d9b7
---

# See How Many Output Tokens Went to Thinking

The changelog states that Messages API responses include usage.output_tokens_details.thinking_tokens, showing how many billed output tokens were thinking tokens. This lets developers see thinking costs on real traffic and tune budgets; when streaming, the breakdown arrives only in the final message_delta event.

## Practical use

Teams can account for the thinking portion of billed output on real API traffic and use it to inform budget decisions.

## Evidence and limitations

The post covers only the usage field and streaming timing, with no budget-tuning guidance or demonstrated cost savings.

[Source](https://claude.com/changelog/thinking-tokens-in-usage)
