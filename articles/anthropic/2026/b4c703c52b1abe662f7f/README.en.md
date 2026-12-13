# 1M context is now generally available for Opus 4.6 and Sonnet 4.6

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-13

Claude's blog announces general availability of the 1M token context window for Opus 4.6 and Sonnet 4.6. The full window is billed at standard prices (Opus 4.6 $5/$25 per million tokens, Sonnet 4.6 $3/$15) with no long-context premium, and requests over 200K tokens no longer need a beta header. The media limit rises to 600 images or PDF pages per request (previously 100); Anthropic reports Opus 4.6 scores 78.3% on MRCR v2 at this context length and cites several companies reporting fewer compaction events and benefits in code review and legal document analysis workflows.

## Practical use

Helps developers evaluate costs and access for the full 1M window on Claude Platform, Amazon Bedrock, Google Cloud Vertex AI, and Microsoft Foundry; Claude Code Max, Ultra, Team, and Enterprise users automatically get 1M context in Opus 4.6 sessions, reducing compaction and information loss.

## Evidence and limitations

This is an official product announcement; the MRCR v2 score and reported customer efficiency gains are self-reported or user feedback, not independently verified. Pricing and availability reflect the time of announcement.

[Source](https://claude.com/resources/articles/1m-context-ga)
