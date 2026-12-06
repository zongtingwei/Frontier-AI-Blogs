# Call Claude from Apple's Foundation Models framework

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-09

The blog introduces a new Swift package that integrates Claude with Apple's Foundation Models framework, letting apps call server-side Claude through the same LanguageModelSession API used for Apple's on-device model. Apps can keep quick, local tasks on the device and send requests requiring multistep reasoning, code generation, web search, or code execution to Claude; the package was in beta at the time.

## Practical use

It provides an integration reference for Swift apps that allocate tasks between on-device and server-side models through a unified session API.

## Evidence and limitations

The source lists iOS 27, iPadOS 27, macOS 27, visionOS 27, and watchOS 27 as supported systems, but provides no integration examples, performance benchmarks, or stability data. It therefore does not establish current availability.

[Source](https://claude.com/changelog/claude-in-apple-foundation-models)
