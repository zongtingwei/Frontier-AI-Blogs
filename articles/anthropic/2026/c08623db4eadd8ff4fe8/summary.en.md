---
article_id: c08623db4eadd8ff4fe8
source_content_hash: 04dc828fc612cd9eec0e42c8c8c6271a2aac09afb8a00c05e6e1c9bba3ca3d5c
source_summary_hash: 0c5911ff7bb2ae9f8532c777f836a95a7040cb50ce87738e87edf1482475e74a
generated_at: '2026-12-04T12:17:25+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: with substantial gains over Sonnet 4.6 in reasoning, tool use, coding,
  and knowledge work
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:26+00:00'
  input_hash: cf23794bcf9a94d872ef137af9cc421c5ac40c42ff8611c5656dddea1514bf0f
---

# Claude Sonnet 5 Launch and Sonnet 4.6 Migration Notes

Anthropic reported substantial gains over Sonnet 4.6 in reasoning, tool use, coding, and knowledge work, with performance close to Opus 4.8 at a lower price. Introductory pricing through August 31 was $2 per million input tokens and $10 per million output tokens. Sonnet 5 was available on all plans and was the default for Free and Pro, while Max, Team, and Enterprise users could select it. Migration notes included a 1M-token context window, 128K maximum output tokens, and adaptive thinking enabled by default. Manual extended thinking with budget_tokens and non-default temperature, top_p, or top_k values returned 400 errors, and a new tokenizer produced about 30% more tokens for the same text.

## Practical use

The details support model selection, introductory API cost calculations, and migration planning for sampling parameters, thinking budgets, and token-volume estimates.

## Evidence and limitations

The performance and agentic-capability claims were official statements without benchmark details or independent verification in the blog. The quoted pricing was introductory and valid only through August 31, not a long-term price commitment.

[Source](https://claude.com/changelog/claude-sonnet-5)
