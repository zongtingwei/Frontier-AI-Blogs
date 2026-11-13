---
article_id: 6d32c6450e41928930d3
source_content_hash: 0c089a4ba91c7b03536eceefb7598061499364d0266780eb77fe2a83d0a4ab0e
source_summary_hash: d81dc2301e343361113c9fc3bcf0e476bf5122c79fc2c12f30a257daaa5d3328
generated_at: '2026-11-13T10:42:29+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: A higher price per token doesn't always mean a higher cost per task,
  or a better result.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:55:10+00:00'
  input_hash: 08892663d1dcc9a8d13b47fff108022fe25d2f4f0b3359653e0c826927aecede
---

# Which Claude model should you build with? Fable, Opus, Sonnet, or Haiku

The article provides a Claude model selection guide as of its writing, suggesting most coding and knowledge work start with Opus 5.5 at medium reasoning effort, then move to Sonnet, Haiku, or Fable depending on task complexity. It emphasizes first providing automatically verifiable result checks, then adjusting reasoning effort or upgrading models, and evaluating plans against per-task cost, latency, caching, and context. It also discusses sub-agent division of labor, cross-model compatibility of thinking records, and API migration constraints.

## Practical use

Offers an executable selection process: pull real tasks, define pass criteria, compare completion costs across multiple models and reasoning levels, then validate with shadow traffic.

## Evidence and limitations

Prices, model aliases, and interface rules reflect the article's time; performance comparisons come from specific public or internal benchmarks and cannot be extrapolated to all tasks, and multi-model and advisor modes are not necessarily better than a single model.

[Source](https://claude.dev/blog/which-claude-model-should-you-build-with)
