---
article_id: b4c703c52b1abe662f7f
source_content_hash: dd583ca60e4e1c6df21dde9db89a5648e846d46a45428f99278a0f8daf92c108
source_summary_hash: d98c941288ba27466a6bb07805860a424da2ab48e53c4fe1dafb0bc28524ad81
generated_at: '2026-11-13T10:48:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'There''s no multiplier: a 900K-token request is billed at the same
  per-token rate as a 9K one.'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:03+00:00'
  input_hash: b2f54c80e36ea0ee1b2d3e60894558d736bee49324c5dd1106de532475770c89
---

# 1M context is now generally available for Opus 4.6 and Sonnet 4.6

The article announces general availability of 1-million-token context for Opus 4.6 and Sonnet 4.6, with standard per-token pricing across the whole window, no long-context surcharge, and an increased per-request cap of 600 images or PDF pages. Requests over 200K tokens no longer require a beta header, and Claude Code plans on Opus 4.6 get 1M context by default. Anthropic reports an MRCR v2 score of 78.3% for Opus 4.6 and cites customer feedback in code review, legal, and research scenarios.

## Practical use

Helps assess whether large documents, code diffs, and long task traces can fit in one window, and how extended context affects chunking, compression, and cost design.

## Evidence and limitations

Context capacity and a single retrieval benchmark do not guarantee accurate completion of arbitrary long tasks; customer feedback on quality and reduced compression is not a controlled experiment. Plans, channels, and pricing are as of the article's publication.

[Source](https://claude.com/resources/articles/1m-context-ga)
