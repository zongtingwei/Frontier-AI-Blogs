# Reducing Cost and Improving Performance with Claude Platform: Caching, Prompts, and Effort Calibration

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-08

The article describes three ways to cut Claude application costs without sacrificing performance: raising prompt cache hit rates (keeping prefix bytes identical, lazy-loading tools, warming caches, avoiding TTL expiry), using /claude-api prompt-audit to remove outdated prompt anti-patterns (like "verify twice", contradictory rules, manual scratchpads), and using /claude-api hillclimb to search for the optimal model and effort combination on an evaluation set. In a customer support benchmark, migrating from Opus 4.8 to Opus 5.5 cut costs about 18%, and prompt-audit reduced them a further 9% while improving accuracy by about 2 percentage points; hillclimb raised accuracy from 78.6% to 90.5% at roughly one-fifth the cost on 14 held-out tickets.

## Practical use

Gives Claude API developers an actionable cost-optimization checklist: cache management tips, prompt anti-patterns to clean up when migrating to frontier models, guidance on choosing effort levels, and use cases for three Claude Code commands (prompt-audit, cost-optimize, hillclimb).

## Evidence and limitations

Cost and performance figures come from Anthropic's own benchmarks (customer support, LegalBench, tau2-bench, SWE-bench Verified, etc.) based on 2026-era models including Opus 5/5.5, Sonnet 5, and Fable 5/5.1; gains vary by task type, and hillclimb results depend on the quality of the evaluation set provided.

[Source](https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform)
