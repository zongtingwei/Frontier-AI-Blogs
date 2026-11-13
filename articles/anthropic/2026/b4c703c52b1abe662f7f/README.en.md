# 1M context is now generally available for Opus 4.6 and Sonnet 4.6

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-13

The article announces general availability of 1-million-token context for Opus 4.6 and Sonnet 4.6, with standard per-token pricing across the whole window, no long-context surcharge, and an increased per-request cap of 600 images or PDF pages. Requests over 200K tokens no longer require a beta header, and Claude Code plans on Opus 4.6 get 1M context by default. Anthropic reports an MRCR v2 score of 78.3% for Opus 4.6 and cites customer feedback in code review, legal, and research scenarios.

## Practical use

Helps assess whether large documents, code diffs, and long task traces can fit in one window, and how extended context affects chunking, compression, and cost design.

## Evidence and limitations

Context capacity and a single retrieval benchmark do not guarantee accurate completion of arbitrary long tasks; customer feedback on quality and reduced compression is not a controlled experiment. Plans, channels, and pricing are as of the article's publication.

[Source](https://claude.com/resources/articles/1m-context-ga)
