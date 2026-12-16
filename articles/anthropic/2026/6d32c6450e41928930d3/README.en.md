# Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-09

The blog introduces the current Claude model lineup (Haiku 5.5, Sonnet 5.5, Opus 5.5, Fable 5.2, plus Mythos 5.2 for verified-plan users) and gives selection guidance by task: start most coding and knowledge work on Opus 5.5 at medium effort, use Sonnet 5.5 for well-scoped tasks, Haiku 5.5 for high-volume classification and extraction, and Fable 5.2 for the hardest technical projects. It lists API pricing (e.g., Opus 5.5 at $4 input / $20 output per million tokens), notes all four models have 1M-token context and 128K max output, and covers subagent division of labor, caching costs, multi-agent orchestration, the advisor tool, and API differences when switching models (thinking blocks, forced tool use, safety fallbacks). It also includes a four-step process for testing candidate models on your own tasks.

## Practical use

Helps developers choose models and effort levels by task type, cost, and latency on Claude Platform and Claude Code; the task-to-model tables and pricing table can be used directly for cost estimation, and subagent configuration examples (such as a log-reader with model: haiku) are copy-paste ready.

## Evidence and limitations

Prices are Claude API list prices at the time of writing, and features/behavior reflect the blog's publication date. Benchmark figures for SWE-bench Pro, Terminal-Bench 3.0, and FrontierCode 2.0 are Anthropic self-reported and some are internal benchmarks, so real results need validation on your own tasks; the advisor tool is beta, and the blog notes most of its pairings did not clearly beat using the executor model alone.

[Source](https://claude.dev/blog/which-claude-model-should-you-build-with)
