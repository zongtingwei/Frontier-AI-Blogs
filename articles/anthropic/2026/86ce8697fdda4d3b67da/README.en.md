# Code Mode Supports Multiple Cloud Providers

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-23

The blog explains that Claude Code users on Amazon Bedrock, Google Cloud's Agent Platform, Microsoft Foundry, or Claude Platform on AWS could enable Code Mode in terminal sessions. It combines related tool calls into one piece of JavaScript for jobs such as repeated cross-file edits; users needed version 2.1.331 or later, had to check requirements, and launch with the specified environment variable.

## Practical use

It provides a batching approach for tool calls in cloud-deployed Claude Code, reducing fragmented calls during repetitive multi-file operations.

## Evidence and limitations

It was experimental, off by default, and required explicit activation. It covered only the listed cloud access routes and required the stated version and other operating conditions.

[Source](https://claude.com/changelog/code-mode-on-cloud-providers)
