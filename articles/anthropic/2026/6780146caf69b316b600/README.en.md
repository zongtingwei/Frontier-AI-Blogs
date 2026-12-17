# Rust SDK for the Claude API Enters Public Beta

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-16

Anthropic released a public-beta Rust SDK installable from crates.io with `cargo add anthropic`. It provides typed requests and responses and supports streaming, structured outputs, retries, pagination, and OpenTelemetry tracing across the Claude API, Amazon Bedrock, Claude Platform on AWS, Anthropic- or Google-managed Claude Models on Google Cloud, and Microsoft Foundry.

## Practical use

Rust developers can build Claude applications through typed interfaces and reuse streaming, retry, and observability capabilities across multiple hosted platforms.

## Evidence and limitations

The SDK was still in public beta, and minor releases before version 1.0 may contain breaking changes, so production users need to account for upgrade compatibility.

[Source](https://claude.com/changelog/rust-sdk-for-claude-api)
