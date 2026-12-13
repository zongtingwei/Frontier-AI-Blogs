---
article_id: fb121103dc704c8c7824
source_content_hash: 0c8f80933018378838bb5840a51507f1457fbb4a0883c1023d6d5033dc16302a
source_summary_hash: bc8ef53574afdff1a0d6fbafdcb53023664b9fa2d57197abe79741bfafe852f2
generated_at: '2026-12-13T12:41:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We recommend starting with the simplest pattern that could work, watching
  where it struggles
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:04+00:00'
  input_hash: a1b80cb31a05aa9ab9ad717b6f604982084895463a021214a4520a5b77100eb5
---

# Multi-agent coordination patterns: Five approaches and when to use them

The blog describes five multi-agent coordination patterns—generator-verifier (quality checking), orchestrator-subagent (task decomposition), agent teams (parallel long-running subtasks), message bus (event-driven pipelines), and shared state (collaborative state sharing)—explaining each one's mechanics, when it fits, and why it fails. It contrasts the patterns with examples like code review, codebase migration, and security operations, and offers guidance on choosing and evolving patterns based on structural questions such as how tasks decompose, how predictable the workflow is, and how long context must persist.

## Practical use

Useful for matching a coordination pattern to a concrete scenario when selecting an architecture for a multi-agent system: generator-verifier for quality-critical work with clear standards, orchestrator-subagent for fixed workflows, message bus for event-driven and ecosystem-expanding cases, and shared state for collaborative research. The blog recommends starting with orchestrator-subagent in most cases and evolving after observing bottlenecks.

## Evidence and limitations

The content reflects the Claude team's engineering experience and is a reference methodology without quantitative benchmarks or production validation data. The examples are illustrative scenarios, and the deeper case studies the blog promises are not included in this article.

[Source](https://claude.com/resources/articles/multi-agent-coordination-patterns)
