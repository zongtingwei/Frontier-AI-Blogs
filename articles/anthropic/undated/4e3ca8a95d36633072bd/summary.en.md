---
article_id: 4e3ca8a95d36633072bd
source_content_hash: c58017750e0e573607d2510290da810ddbb34899878acffe19660b7cbe460fea
source_summary_hash: aac3b8f1dc83c79720d682d67e57320f4bed700596997ce996b9b911de43fee3
generated_at: '2026-12-13T12:43:07+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: runs 30%+ faster, and costs up to 30% less for most work
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:44:04+00:00'
  input_hash: 0d73354e377799e266aad201953d811310edbe28abb92b937c69fe0dd852d2e2
---

# Claude Sonnet 5.5 release blog: performance, cost, and safety

Anthropic's blog introduces Claude Sonnet 5.5 as the second model in the Claude 5.5 family, positioned as a faster, cheaper model for everyday tasks than Opus 5.5. The company reports it runs over 30% faster than Sonnet 5 with up to 30% lower per-task cost, scores 70.6% on Terminal-Bench 4.0 (vs. 10.3% for Sonnet 5), and improves on benchmarks like FrontierCode, CursorBench, and GDPval-AA. Pricing is $2 per million input tokens and $10 per million output tokens, $0.10 for cached reads; for the first time a Sonnet model ships with cybersecurity defenses, anti-distillation classifiers, and preserved thinking.

## Practical use

Readers get the benchmark scores, cost-efficiency comparisons against Sonnet 5 and Opus 5.5, effort-level defaults (Medium for apps, High for the platform), migration notes such as switching to the between_tools setting to disable thinking, and availability details across platforms.

## Evidence and limitations

Performance figures come from Anthropic's own reporting and third-party evaluations (Artificial Analysis, Surge AI), some of which used pre-release deployments containing a structured-output bug; customer quotes (Epic, Unity, Slack) are self-reported efficiency results, not independently verified. Anthropic also notes Opus 5.5 remains clearly stronger on complex open-ended work requiring sustained judgment, and the behavioral audit's roughly 1,850 scenarios cannot cover all potential dispositions.

[Source](https://www.anthropic.com/claude-sonnet-5-5)
