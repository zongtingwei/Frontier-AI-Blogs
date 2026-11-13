---
article_id: fb121103dc704c8c7824
source_content_hash: bbb0e5b49aa7e492dcd6d6a12d02bb31b5f10ce69de8b9f3c64eba7933b9212b
source_summary_hash: fab07f201266cfdc056d14a1b03b8fae9295ceb8a4e02b1aa2beedb7f4ccd49f
generated_at: '2026-11-13T10:56:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We recommend starting with the simplest pattern that could work, watching
  where it struggles
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:18+00:00'
  input_hash: 0e123d316b00375daedb4b172991d59f94ac2c3a268513025ed533bce8007938
---

# Multi-agent coordination patterns: Five approaches and when to use them

The article compares five coordination patterns — generator-verifier, orchestrator-subagent, agent team, message bus, and shared state — matching them respectively to clear acceptance criteria, bounded task decomposition, long-term independent work, event-driven workflows, and collaborative knowledge accumulation. Selection hinges on context retention duration, task dependencies, and information flow; it also analyzes risks such as verifier failure, coordination bottlenecks, resource conflicts, routing misses, and non-converging loops. The author recommends starting with the simplest viable pattern — orchestrator-subagent for most cases — then evolving or combining patterns based on actual bottlenecks.

## Practical use

Useful for architecture reviews: choose a coordination approach based on task independence, context lifecycle, and information-sharing needs, and design acceptance and termination criteria in advance.

## Evidence and limitations

The content is architectural experience and example analysis, with no unified performance benchmarks across the five patterns. Also, removing the coordinator via shared state does not prove the overall system has no single point of failure.

[Source](https://claude.com/resources/articles/multi-agent-coordination-patterns)
