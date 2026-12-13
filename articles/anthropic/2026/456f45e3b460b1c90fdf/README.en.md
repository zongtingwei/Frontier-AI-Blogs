# Project Glasswing: An initial update

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-05-22

One month into Project Glasswing, roughly 50 partners using Claude Mythos Preview found over 10,000 high- or critical-severity vulnerabilities in systemically important software, with several partners reporting 10x-plus faster vulnerability discovery; Cloudflare alone reported 2,000 vulnerabilities (400 high or critical). Anthropic also scanned 1,000+ open-source projects, where Mythos Preview estimated 6,202 high- or critical-severity findings, of which 1,752 were assessed by six independent security research firms—90.6% were confirmed real and 62.4% confirmed high or critical. The blog says the bottleneck has shifted from finding vulnerabilities to human validation, disclosure, and patching, and offers hardening advice for developers and network defenders.

## Practical use

Provides real-world scale and validated-accuracy figures for AI-assisted vulnerability discovery, details on coordinated disclosure, and concrete official recommendations (shorter patch cycles, stronger defaults, MFA), plus the status of the Claude Security beta, Cyber Verification Program, and open-source scanning tools.

## Evidence and limitations

All data is self-reported by Anthropic and partners (Cloudflare, Mozilla, Oracle, etc.), with some counts relying on Claude's own severity assessments; most findings are still within the 90-day disclosure window with few patches (only 75 of 530 high/critical patched). Mythos Preview is not publicly released, so third-party benchmark results cannot be independently verified, and the defensive advice is general guidance, not a guarantee of security for specific systems.

[Source](https://www.anthropic.com/news/glasswing-initial-update)
