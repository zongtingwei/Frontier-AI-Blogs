# Partnering with Mozilla to improve Firefox's security

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-06

Anthropic describes its partnership with Mozilla, in which Claude Opus 4.6 found 22 Firefox vulnerabilities over two weeks; Mozilla rated 14 as high severity, which the companies say represents nearly one-fifth of Firefox's fixed high-severity vulnerabilities in 2025. The team first had the model reproduce historical CVEs, then hunted new bugs in the current codebase, expanding from the JavaScript engine to other modules, scanning nearly 6,000 C++ files and filing 112 reports; most fixes shipped with Firefox 148. The post also reports exploitation experiments: at roughly $4,000 in API costs over hundreds of runs, the model succeeded in writing working exploits in only two cases, and only in test environments with security mechanisms like sandboxes removed.

## Practical use

It explains a workflow for LLM-driven vulnerability discovery in a real, large codebase: task-verifier self-checking, bulk submissions with minimal test cases, proof-of-concept and candidate-patch reporting, and defender–maintainer triage collaboration—useful for designing AI-assisted security audits and patch validation for one's own projects.

## Evidence and limitations

The data is self-reported by Anthropic and Mozilla; exploits worked only in test environments with sandboxes removed, so they do not demonstrate attack capability against real browsers. Historical CVE reproduction may be affected by training-data contamination, and the timeframes and severity ratings reflect the official reports from this collaboration period.

[Source](https://www.anthropic.com/news/mozilla-firefox-security)
