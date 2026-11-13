# The advisor strategy: Give agents an intelligence boost

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-09

The article introduces the advisor tool, released as a beta at the time: Sonnet or Haiku executes tasks end to end and consults Opus on hard problems, with Opus returning only advice—never calling tools or producing user-facing output. In official evaluations, Sonnet with an advisor gained 2.7 percentage points on SWE-bench Multilingual while cutting per-task cost 11.9%, and Haiku rose from 19.7% to 41.2% on BrowseComp; call caps can be set and usage of the two model types tracked separately.

## Practical use

Provides a cost-optimization approach for on-demand access to a higher-capability model, suited to comparing single-model versus advisor configurations on quality and cost using existing benchmark sets.

## Evidence and limitations

These are official evaluations under specific models, benchmarks, and tool configurations; some comparisons used different thinking and system-prompt settings, so gains cannot be attributed solely to the advisor mechanism, and equal improvements on real tasks are not guaranteed.

[Source](https://claude.com/resources/articles/the-advisor-strategy)
