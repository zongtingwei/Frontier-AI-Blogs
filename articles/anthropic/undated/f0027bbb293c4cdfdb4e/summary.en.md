---
article_id: f0027bbb293c4cdfdb4e
source_content_hash: f1c69a0f7efdf58d6b208653a5979d6eadd9a85e33462e11d510e4c68db89468
source_summary_hash: 584968b1f74bfdb08f3ea77e19c15c8d1c33e4c655eb76dcf141f4eccbf98213
generated_at: '2026-12-13T12:42:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Increased eval accuracy from 25% to 85% after switching to the Claude
  Agent SDK
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:39+00:00'
  input_hash: 3b4b0a67176876c8da01ffee3c76e0256145843d3c0a0b59ca0c2a624da0c965
---

# OffDeal powers every stage of M&A advisory with one Claude-based agent

AI investment bank OffDeal consolidated over 12 independent agent workflows into a single universal agent, Archie, built on the Claude Agent SDK, connecting more than 20 data sources across the full deal lifecycle from lead generation and buyer search to due diligence. After switching to the SDK, internal evaluation accuracy rose from 25% to 60%, then reached 85% after MCP design and prompt optimization, while API call failures from context overflow dropped to zero. Its buyer search agent can run autonomously for up to 4 hours, screening potential acquirers with 10 search methods at roughly $200 per run, versus over a week and more than $12,000 for a traditional analyst team.

## Practical use

Shows how subagent orchestration, automatic compaction, and a modular 'skills' architecture manage very long-context agent applications; offers a concrete reference for teams in finance, due diligence, and similar fields handling hundreds of millions of tokens, from consolidating multiple workflows to enabling non-engineers to build skills.

## Evidence and limitations

The data comes from an official vendor customer case; the evaluation scores are internal benchmarks (a composite across complex qualitative and quantitative metrics, not a simple pass rate) and the performance figures are company-reported and unverified. Results are tied to OffDeal's business model, MCP design, and prompt investment, and are not guaranteed to be reproducible in other settings.

[Source](https://claude.com/customers/offdeal)
