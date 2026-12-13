---
article_id: ea7cfd31aaf21dbe86ca
source_content_hash: c13aee49b5d3bc8cfea8493cafee29f0b9a498d9f4deb60092d28611fd2d7125
source_summary_hash: ef61cd1ace00a9eabacde9283f217d54f95879d9c5daf206f81578b6ec9ba795
generated_at: '2026-12-13T12:42:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: multi-agent system with Claude Opus 4 as the lead agent and Claude
  Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:25+00:00'
  input_hash: b9f7f47fd7df5709bca6cf7fbc6a9fadfb8497a2c19b00bb5cdd0e2abc745fad
---

# How we built our multi-agent research system

Anthropic describes the multi-agent system behind its Claude Research feature: a LeadResearcher analyzes queries and decomposes tasks, spawns parallel subagents that each search independently, and a CitationAgent handles source attribution. In internal evaluations, a multi-agent system using Claude Opus 4 as the lead agent and Claude Sonnet 4 as subagents outperformed single-agent Claude Opus 4 by 90.2%; on the BrowseComp benchmark, token usage explained about 80% of performance variance. The post covers prompt engineering principles (teaching the orchestrator to delegate, scaling effort to query complexity, parallel tool calls) and production reliability engineering practices.

## Practical use

Offers concrete, reusable architecture patterns, prompt engineering techniques, and evaluation methods for multi-agent systems, including LLM-as-judge rubrics, small-sample rapid-start evaluation, error recovery, and rainbow deployment.

## Evidence and limitations

Performance figures come from Anthropic's internal evaluations and the BrowseComp benchmark, i.e., company-reported results. The system ran subagents synchronously at the time, a bottleneck, and the authors note that low-parallelism tasks such as coding are not a good fit for this architecture.

[Source](https://www.anthropic.com/research/multi-agent-research-system)
