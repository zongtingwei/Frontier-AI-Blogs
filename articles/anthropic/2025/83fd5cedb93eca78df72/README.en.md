# Optimize code performance quickly

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-10-06

The article describes two ways to use Claude for performance optimization: analyzing slow functions, algorithmic complexity, and redundant operations in Claude.ai, or using Claude Code to coordinate cross-file changes and generate tests and benchmarks. Using N+1 query elimination as an example, it covers batched queries, preloading, indexing, and caching, and recommends combining traditional profiling to locate hotspots with real measurements to validate changes. It cites Ramp's company-reported adoption and incident triage efficiency figures.

## Practical use

Useful for planning an optimization workflow from hotspot identification and cause analysis to change validation, and for choosing between snippet-level analysis and project-level handling based on problem scope.

## Evidence and limitations

The piece is mainly product usage guidance, lacking concrete optimization experiments and complete benchmarks; Ramp's triage-time data is not a measure of application speed, and the speed-improvement ranges mentioned cannot be treated as performance guarantees.

[Source](https://claude.com/resources/articles/optimize-code-performance-quickly)
