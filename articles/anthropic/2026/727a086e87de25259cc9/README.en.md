# Run Claude Code sessions on your own compute

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-06

The article introduces the then-public-beta self-hosted environment for Claude Code, which can start sessions from web, mobile, desktop, or scheduled tasks, executed by runners inside the customer's network with fixed-capacity and on-demand scaling options. Repository checkouts, build artifacts, and session files stay on customer infrastructure, but prompts, responses, and tool results are still sent to Anthropic for inference and session transcripts are stored; each session uses a separate checkout directory, and platform teams handle operations.

## Practical use

Helps enterprises judge whether internal network access, custom toolchains, and compliance needs justify self-hosting costs, while clarifying the distinction between where code executes and where inference data flows.

## Evidence and limitations

Self-hosted execution does not mean local model inference or that no data leaves the premises. At the time it was limited to Team and Enterprise organizations, off by default, unsupported for ZDR, and requires ongoing maintenance of runner images and related orchestration services.

[Source](https://claude.com/resources/articles/run-claude-code-sessions-on-your-own-compute)
