---
article_id: b4c703c52b1abe662f7f
source_content_hash: 0018fab9b4c9c603fa8640ea9fce72f5090a1a9452404bad9318d76c81865763
source_summary_hash: 53cbdf5917a0a2004caded56458973940f1a8a7d2543201ad414782f6b3e25aa
generated_at: '2026-12-13T12:41:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Standard pricing now applies across the full 1M window for both models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:44+00:00'
  input_hash: a0b5e992b5d6deba939aeac623aaf41eb60e78210d2cd4ac2c8040fbab5b06a6
---

# 1M context is now generally available for Opus 4.6 and Sonnet 4.6

Claude's blog announces general availability of the 1M token context window for Opus 4.6 and Sonnet 4.6. The full window is billed at standard prices (Opus 4.6 $5/$25 per million tokens, Sonnet 4.6 $3/$15) with no long-context premium, and requests over 200K tokens no longer need a beta header. The media limit rises to 600 images or PDF pages per request (previously 100); Anthropic reports Opus 4.6 scores 78.3% on MRCR v2 at this context length and cites several companies reporting fewer compaction events and benefits in code review and legal document analysis workflows.

## Practical use

Helps developers evaluate costs and access for the full 1M window on Claude Platform, Amazon Bedrock, Google Cloud Vertex AI, and Microsoft Foundry; Claude Code Max, Ultra, Team, and Enterprise users automatically get 1M context in Opus 4.6 sessions, reducing compaction and information loss.

## Evidence and limitations

This is an official product announcement; the MRCR v2 score and reported customer efficiency gains are self-reported or user feedback, not independently verified. Pricing and availability reflect the time of announcement.

[Source](https://claude.com/resources/articles/1m-context-ga)
