---
article_id: 155f49d4486d95880da1
source_content_hash: 8dec2a1b721bca790eda5191d7f032f581b3e065398a1d53f4ed17d725adef41
source_summary_hash: 08ed6da2e83126cb1d8aca3bf8c86258482858fd7d6b5c6d15f20987083c153e
generated_at: '2026-12-13T12:40:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Opus 5.5 costs less per token than Opus 5.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:45:12+00:00'
  input_hash: 5e4abf623e65593bc4d7b0debca0be81bd9c93ef555a73455805fcebbce86e5e
---

# What a Task Costs on Opus 5.5

The post breaks down what a single task costs with Opus 5.5 in Claude Code: the number of turns, cache reads, output tokens (including thinking), and model choice together determine the bill. Opus 5.5 cuts input and output prices by 20% and cache-read prices by 60% versus Opus 5, with an official estimate of roughly 40% overall savings for typical workloads. It gives example pricing (input $4/M, output $20/M, cache reads $0.20/M) and cost-reduction practices: default to medium effort, give the model ways to verify its work, use Sonnet/Haiku subagents for retrieval, keep caches warm in long sessions, and use /compact and /clear at appropriate points.

## Practical use

Useful for estimating and optimizing Claude Code session costs: it explains how cache hit rate, effort level, and context size affect spend, shows how to check actual usage with /usage, and offers effort-level and model-pairing strategies to adjust settings.

## Evidence and limitations

Token counts and costs in the post are example estimates based on API list pricing, not guaranteed measurements; the 40% savings is an official estimate for typical workloads. The 18% plus 9% cost reduction from prompt auditing comes from an internal benchmark of 44 tickets that the author notes is illustrative only; the figures of $13 average daily enterprise spend and 90% of users under $30 are from official documentation at the time, and actual costs vary by codebase and usage.

[Source](https://claude.dev/blog/what-a-task-costs-on-opus-5-5)
