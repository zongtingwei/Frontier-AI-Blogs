---
article_id: 7d8133c610b515e009a4
source_content_hash: f48ab69ef0b53e635b48f5ae34dd5dd2009a27aecb31c7e8f02954d74f9954e3
source_summary_hash: dfd66f75ef2f27b8bff083027c485ca8e98d2751c483bcebbd6d196629d24dde
generated_at: '2026-12-13T12:41:21+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sonnet with Opus as an advisor showed a 2.7 percentage point increase
  on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:07+00:00'
  input_hash: 188ad9a595110d0078b8da57b1765d33ad34a422f0141be0598e0c8a63fd4bf4
---

# The advisor strategy: Give agents an intelligence boost

The advisor strategy runs Sonnet or Haiku as the executor for tasks end to end, calling Opus as an advisor for plans, corrections, or stop signals when stuck; the advisor calls no tools and produces no user-facing output. Anthropic offers it via the advisor_20260301 server-side tool on the Claude Platform API, with model switching happening within a single /v1/messages request and usage capped via max_uses. Benchmarks show Sonnet with an Opus advisor scored 2.7 percentage points higher than Sonnet alone on SWE-bench Multilingual with 11.9% lower per-task cost; Haiku with an Opus advisor scored 41.2% on BrowseComp, more than double its solo 19.7%, while costing 85% less than Sonnet alone.

## Practical use

Developers can implement the pattern by declaring the advisor_20260301 tool in the Messages API: advisor tokens are billed separately at the advisor model rate and itemized in the usage block for tracking. It suits high-frequency tasks where intelligence and cost must be balanced, and Anthropic recommends comparing Sonnet alone, Sonnet with an Opus advisor, and Opus alone on your own evals.

## Evidence and limitations

Results come from Anthropic's official evaluations on specific benchmarks (SWE-bench Multilingual, BrowseComp, Terminal-Bench 2.0), which differ in settings like thinking toggle, system prompts, and attempt counts. The advisor tool was offered in beta (requiring the anthropic-beta: advisor-tool-2026-03-01 header), client quotes are company-reported results, and real-world effects vary by task.

[Source](https://claude.com/resources/articles/the-advisor-strategy)
