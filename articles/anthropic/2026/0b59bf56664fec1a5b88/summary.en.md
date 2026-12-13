---
article_id: 0b59bf56664fec1a5b88
source_content_hash: f729c81c88675bce9179648ba24b3c9c77786ab81c0e2059350deb77f8942c4c
source_summary_hash: d21148147204f6327bf51e79baa797e069225f31fb60385d2f7e82803a61fbed
generated_at: '2026-12-13T12:40:36+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: maximize the prompt cache hit rate, remove anti-patterns from your
  prompts when upgrading to frontier Claude models
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:05+00:00'
  input_hash: 702d6d5bc32f481bb6a4e018be5578a243b6cac69e5495294687ceb162026eb3
---

# Reducing Cost and Improving Performance with Claude Platform: Caching, Prompts, and Effort Calibration

The article describes three ways to cut Claude application costs without sacrificing performance: raising prompt cache hit rates (keeping prefix bytes identical, lazy-loading tools, warming caches, avoiding TTL expiry), using /claude-api prompt-audit to remove outdated prompt anti-patterns (like "verify twice", contradictory rules, manual scratchpads), and using /claude-api hillclimb to search for the optimal model and effort combination on an evaluation set. In a customer support benchmark, migrating from Opus 4.8 to Opus 5.5 cut costs about 18%, and prompt-audit reduced them a further 9% while improving accuracy by about 2 percentage points; hillclimb raised accuracy from 78.6% to 90.5% at roughly one-fifth the cost on 14 held-out tickets.

## Practical use

Gives Claude API developers an actionable cost-optimization checklist: cache management tips, prompt anti-patterns to clean up when migrating to frontier models, guidance on choosing effort levels, and use cases for three Claude Code commands (prompt-audit, cost-optimize, hillclimb).

## Evidence and limitations

Cost and performance figures come from Anthropic's own benchmarks (customer support, LegalBench, tau2-bench, SWE-bench Verified, etc.) based on 2026-era models including Opus 5/5.5, Sonnet 5, and Fable 5/5.1; gains vary by task type, and hillclimb results depend on the quality of the evaluation set provided.

[Source](https://claude.com/resources/articles/reducing-cost-and-improving-performance-with-claude-platform)
