# How we made claude.ai 3x faster in two weeks

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-23

Anthropic describes a two-week performance sprint that, per the company, made the web and desktop core experience about 3x faster, with 75th-percentile first-load-to-input time on web dropping from 3.1s to 0.55s. Claude located bottlenecks, built benchmarks, submitted optimizations, and monitored deployments, while humans set goals, made experience tradeoffs, and approved each change. The key method was validating that lab metrics correlated with real-world latency, then locking in gains via CI performance gates, feature flags, gradual rollouts, and production monitoring.

## Practical use

Offers a replicable workflow for AI-assisted performance engineering: define user-journey metrics, validate proxy metrics, then codify confirmed optimizations as automated regression checks.

## Evidence and limitations

Results are from an internal engineering report using the research models and toolchain of the time; the ~3x speedup applies to selected core experiences, not all requests or model generation speed. The article notes the 95th percentile, other journeys, and very long conversations still need improvement.

[Source](https://claude.dev/blog/how-we-made-claude-ai-faster)
