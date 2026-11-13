# Assessing Claude Mythos Preview's cybersecurity capabilities

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-07

Anthropic reports internal testing of Mythos Preview in vulnerability discovery, exploit development, and reverse engineering of closed-source software, combining benchmarks with real zero-day cases to show capability changes. Anthropic reports the model found long-standing OpenBSD and FFmpeg vulnerabilities and produced working exploits in FreeBSD and Linux cases, while noting some findings could not be exploited. The article describes isolated testing, human verification, and coordinated disclosure, and advises defenders to shorten patch cycles and expand automated triage and response.

## Practical use

Provides a methodological reference for security teams evaluating model-assisted vulnerability research, especially for distinguishing finding a flaw, verifying severity, and completing actual exploitation.

## Evidence and limitations

The evidence is mainly from Anthropic's own testing; over 99% of findings were unpatched at the time and most details cannot be publicly verified. Known-vulnerability experiments cannot fully rule out training-data memorization, and some demonstrations relied on specific permission configurations.

[Source](https://www.anthropic.com/research/mythos-preview)
