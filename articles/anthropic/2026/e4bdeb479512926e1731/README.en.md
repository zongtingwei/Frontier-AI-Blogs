# How we contain Claude across products

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-25

Anthropic's blog describes its containment architectures for limiting the "blast radius" of its agent across three products: claude.ai uses temporary server-side sandboxes isolated with gVisor containers; Claude Code combines human-in-the-loop approvals with OS-level sandboxing, reducing permission prompts by 84%; Claude Cowork uses local VM isolation with files mounted in read-only, read-write, or non-deletable modes. The post reviews several security incidents: hooks that executed before the trust dialog, direct prompt injection via employee user identities (24 of 25 retry attempts succeeded in exfiltrating data), exfiltration via the api.anthropic.com allowlist, and how VM isolation prevented EDR tools from observing activity.

## Practical use

Offers concrete engineering patterns and lessons for building security boundaries in AI agent systems: prefer hard environment-level boundaries over probabilistic model-level defenses; match isolation strength to user technical ability; and note that self-built components (like allowlist proxies) are more prone to flaws than mature infrastructure. It also discusses forward-looking risks such as persistent memory poisoning, multi-agent trust escalation, and agent identity.

## Evidence and limitations

It is Anthropic's own account, based on its specific products and some internal red-team and telemetry data (e.g., a 93% approval rate, 24/25 exfiltration success), without independent third-party verification. Some metrics (such as Claude Opus 4.7's injection success rate on the Gray Swan benchmark) are vendor-reported, and the security architecture descriptions reflect only the state at the time of writing, with no guarantee of continued applicability.

[Source](https://www.anthropic.com/research/how-we-contain-claude)
