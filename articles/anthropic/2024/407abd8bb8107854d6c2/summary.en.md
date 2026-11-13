---
article_id: 407abd8bb8107854d6c2
source_content_hash: fcdd4350c950cdfd85a5e18078d0da5bf6ba800c8d8921b2a21f35c7b8506151
source_summary_hash: cbdb14dc204ca071a3e37f709f29593f1d3c6134a029ca8b139a40eb811a4e3e
generated_at: '2026-11-13T10:56:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Fine-tuning improved classification accuracy from 81.5% to 99.6% while
  reducing tokens per query by 85%.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: 9cb691b39a59839b2d704731a42e8ad0f959ed469e9576af5af1711efbb23b2a
---

# Fine-tune Claude 3 Haiku in Amazon Bedrock

The article describes customizing Claude 3 Haiku in Amazon Bedrock using high-quality prompt-answer pairs, with testing and iteration via the console or API. In an official comment-moderation example, classification accuracy rose from 81.5% to 99.6% and token usage per query dropped 85%; customer feedback and expectations are also cited. The original launch offered a text fine-tuning preview with up to 32K context, and page updates state the feature became generally available in November 2024.

## Practical use

Provides a case for judging whether domain classification, fixed-format outputs, and customer-service workflows are suitable for fine-tuning, and outlines training data preparation and iteration paths.

## Evidence and limitations

The moderation example's full evaluation design is not described in the provided text. Customer metrics are company-reported, and Thomson Reuters' fine-tuning benefits are largely anticipated, so results should not be generalized.

[Source](https://claude.com/resources/articles/fine-tune-claude-3-haiku)
