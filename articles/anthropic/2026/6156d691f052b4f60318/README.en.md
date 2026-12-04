# Python SDK 1.0 Introduces Breaking Changes

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-20

Python SDK 1.0 was a breaking release requiring Python 3.10 or later. It moved the HTTP layer from httpx to httpx2, a maintained API-compatible fork, and removed the legacy Text Completions API, the temperature, top_p, and top_k parameters on Messages methods, and the tool runner's client-side compaction_control. Users of httpx-based tracing or mocking tools such as OTel, Sentry, or respx had to call httpx2.alias_httpx() at startup or those tools would silently stop seeing SDK traffic. On the async client, with_raw_response results required await response.parse(), and AnthropicBedrock raised an error without a configured AWS region instead of defaulting to us-east-1.

## Practical use

It provides an upgrade checklist covering interpreter requirements, removed parameters, observability, asynchronous response parsing, and Bedrock region configuration.

## Evidence and limitations

The announcement points to a migration guide but does not reproduce its complete snippets, compatibility tests, or performance results; dependencies and application behavior still require testing.

[Source](https://claude.com/changelog/python-sdk-1-0)
