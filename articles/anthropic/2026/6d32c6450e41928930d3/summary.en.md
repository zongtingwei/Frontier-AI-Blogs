---
article_id: 6d32c6450e41928930d3
source_content_hash: 6330aae50f7be466f5fd51438be1d862cc3612cc576ce04c97286aa02d537aa1
source_summary_hash: ea9d430e2f5b00bf6b60ea39922153326a0713d5e5026409280e145b58be3118
generated_at: '2026-12-16T03:47:05+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: you should start most work on Opus 5.5 at its default effort level
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:48:15+00:00'
  input_hash: cda0773104d79331cf86aa7c443430aec3fcbf3203d629e30632b3481436bea9
---

# Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku

The blog introduces the current Claude model lineup (Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.2, plus Mythos 5.2 for verified-plan users) and gives selection guidance by task: start most coding and knowledge work on Opus 5.5 at medium effort, use Sonnet 5.5 for well-scoped tasks, Haiku 5.5 for high-volume classification and extraction, and Fable 5.2 for the hardest technical projects. It lists API pricing (e.g., Opus 5.5 at $4 input / $20 output per million tokens), notes all four models have 1M-token context and 128K max output, and covers subagent division of labor, caching costs, multi-agent orchestration, the advisor tool, and API differences when switching models (thinking blocks, forced tool use, safety fallbacks). It also includes a four-step process for testing candidate models on your own tasks.

## Practical use

Helps developers choose models and effort levels by task type, cost, and latency on Claude Platform and Claude Code; the task-to-model tables and pricing table can be used directly for cost estimation, and subagent configuration examples (such as a log-reader with model: haiku) are copy-paste ready.

## Evidence and limitations

Prices are Claude API list prices at the time of writing, and features/behavior reflect the blog's publication date. Benchmark figures for SWE-bench Pro, Terminal-Bench 3.0, and FrontierCode 2.0 are Anthropic self-reported and some are internal benchmarks, so real results need validation on your own tasks; the advisor tool is beta, and the blog notes most of its pairings did not clearly beat using the executor model alone.

[Source](https://claude.dev/blog/which-claude-model-should-you-build-with)
