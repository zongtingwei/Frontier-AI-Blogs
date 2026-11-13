# A postmortem of three recent issues

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-09-17

Anthropic's postmortem covers three infrastructure problems causing intermittent Claude quality degradation: misrouted context-server traffic, corrupted generated outputs, and a compilation error affecting approximate top-k on TPUs. The issues overlapped due to differing traffic distribution, batch sizes, and model configurations, and standard evaluations failed to catch user-reported problems in time. Fixes included routing repairs, config rollback, and switching to higher-precision exact top-k, with commitments to continuous production evaluation and better feedback debugging tools.

## Practical use

A fault case study for model-serving engineering on cross-hardware consistency, sampling numerical precision, and production-traffic validation, clarifying how infrastructure changes affect output quality.

## Evidence and limitations

This is a vendor-internal postmortem without full raw request data; the compilation issue's effect on Haiku 3.5 was confirmed, but its effect on some other models remained suspected, with Sonnet 4 not reproducible.

[Source](https://www.anthropic.com/research/a-postmortem-of-three-recent-issues)
