# Claude Sonnet 5.5 release blog: performance, cost, and safety

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

Anthropic's blog introduces Claude Sonnet 5.5 as the second model in the Claude 5.5 family, positioned as a faster, cheaper model for everyday tasks than Opus 5.5. The company reports it runs over 30% faster than Sonnet 5 with up to 30% lower per-task cost, scores 70.6% on Terminal-Bench 4.0 (vs. 10.3% for Sonnet 5), and improves on benchmarks like FrontierCode, CursorBench, and GDPval-AA. Pricing is $2 per million input tokens and $10 per million output tokens, $0.10 for cached reads; for the first time a Sonnet model ships with cybersecurity defenses, anti-distillation classifiers, and preserved thinking.

## Practical use

Readers get the benchmark scores, cost-efficiency comparisons against Sonnet 5 and Opus 5.5, effort-level defaults (Medium for apps, High for the platform), migration notes such as switching to the between_tools setting to disable thinking, and availability details across platforms.

## Evidence and limitations

Performance figures come from Anthropic's own reporting and third-party evaluations (Artificial Analysis, Surge AI), some of which used pre-release deployments containing a structured-output bug; customer quotes (Epic, Unity, Slack) are self-reported efficiency results, not independently verified. Anthropic also notes Opus 5.5 remains clearly stronger on complex open-ended work requiring sustained judgment, and the behavioral audit's roughly 1,850 scenarios cannot cover all potential dispositions.

[Source](https://www.anthropic.com/claude-sonnet-5-5)
