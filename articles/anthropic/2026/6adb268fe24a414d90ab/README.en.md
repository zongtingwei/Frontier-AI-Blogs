# Fast Mode Retirement for Claude Opus 4.8

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-30

The changelog stated that fast mode for Claude Opus 4.8 would end on November 30, 2026. Afterward, requests to claude-opus-4-8 with speed: "fast" would return an error, causing applications that still sent them to fail. To continue using fast mode, developers needed to switch to claude-opus-5-5 while leaving speed: "fast" unchanged.

## Practical use

Maintainers of affected applications could update the model identifier before retirement to avoid failed requests.

## Evidence and limitations

The migration guidance applies only to the specified models and speed: "fast" requests; the changelog gives no compatibility results for other modes or models.

[Source](https://claude.com/changelog/fast-mode-opus-4-8-removal)
