# Automatic fallback model selection by refusal category

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

Setting fallbacks to default makes the API retry a declined request on the fallback model recommended for that refusal category, so callers do not have to select models or write retry logic. If no fallback is recommended for a category, the refusal stands and no retry occurs.

## Practical use

It simplifies server-side handling of model fallbacks by refusal reason and reduces client-side model mapping and retry code.

## Evidence and limitations

Server-side fallback was in beta, and this mode required the server-side-fallback-2026-07-01 header. The changelog does not list refusal categories, recommended models, or conditions for a successful retry.

[Source](https://claude.com/changelog/fallbacks-default-mode)
