# Refusal Responses Now Explain Why

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-28

The changelog states that when Claude declines a request, the response's stop_details field provides a category (cyber, bio, or null) and a human-readable explanation. Applications can therefore route different kinds of refusals to appropriate next steps instead of presenting every user with the same dead end.

## Practical use

Developers can use the category and explanation to build differentiated refusal handling, routing, and user messaging.

## Evidence and limitations

The post describes the response field and its purpose but gives no integration examples or effectiveness data.

[Source](https://claude.com/changelog/refusal-stop-details)
