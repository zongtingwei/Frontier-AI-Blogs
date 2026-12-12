---
article_id: 73461b3e97af0d93277a
source_content_hash: 73bc94b26bac2880efb97448408c98009cffa9af582d42703e1f53b306655540
source_summary_hash: a4ace7824cadc2bc1e233ba14904a632af061b30c1f4275972a7dac65b05c71d
generated_at: '2026-12-12T02:42:41+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: reducing API prices for Sol and Luna by 50% compared with their GPT-5.6
  promotional pricing
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:43:32+00:00'
  input_hash: b8e3105b951ce14ece6c157d846d8e365ae5d375138ef5376bde04c02bb7b67d
---

# Introducing GPT-6 Sol and Luna

OpenAI's blog introduces GPT-6 Sol and GPT-6 Luna, two new models trained with methods similar to GPT-6 Astra and focused on cost efficiency, with API prices 50% lower than the corresponding GPT-5.6 models. Officially reported results: Sol scores 33.2% on AutomationBench at roughly 9% of Claude Opus 5's cost, and 68.8% on DeepSWE v1.1, close to Claude Fable 5's 69.9% with about 80% lower per-task cost. The post also covers prompt caching improvements (90% discount on cached reads), a factual error rate about half that of the previous generation, and how Sol/Luna are available in ChatGPT Work, Codex, and the API.

## Practical use

Useful for understanding Sol/Luna's positioning, pricing, and benchmark results at the time, plus concrete API prompt-caching tools and configuration options (cache diagnostics tool, explicit breakpoints, and adjusting reasoning effort without breaking the cache).

## Evidence and limitations

All benchmark figures are OpenAI self-reported, with some competitor scores taken from public reports under differing methodologies (e.g., Claude Fable 5.1's cost excludes Opus 5 fallback costs on roughly 40% of tasks). Factuality evaluation is based on user-flagged errors from atypical conversations, alignment tests use deliberately difficult scenarios that don't reflect typical failure rates, and evaluation conditions may differ from production ChatGPT.

[Source](https://openai.com/index/introducing-gpt-6-sol-and-luna)
