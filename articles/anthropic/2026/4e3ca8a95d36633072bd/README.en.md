# Claude Sonnet 5.5: A Faster, Cheaper Mid-Tier Model

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-09-28

Anthropic released Claude Sonnet 5.5, the second model in the Claude 5.5 family, positioned as a fast, low-cost complement to Opus 5.5, suited to well-scoped everyday tasks like bug fixes, documentation, slides, and spreadsheets. The company reports it generates output over 30% faster than Sonnet 5, costs up to 30% less for most work, scores 70.6% on Terminal-Bench 4.0 (vs 10.3% for Sonnet 5), and scores only two points below Opus 5.5 on GDPval-AA. Pricing matches Sonnet 5 ($2/M input tokens, $10/M output, cache reads cut to $0.10); due to improved cyber capabilities it is the first Sonnet with cybersecurity safeguards and fallbacks plus a new anti-distillation classifier, while biosafety protections match Sonnet 5.

## Practical use

Readers can use it to review Sonnet 5.5's benchmark scores, cost-quality tradeoffs across effort tiers (the low tier beats Sonnet 5's best scores on some benchmarks at roughly a tenth of the cost), cited customer experiences, and migration notes from Sonnet 5, including switching thinking to the between_tools setting and platform availability.

## Evidence and limitations

All performance and cost figures come from Anthropic's own reports and some customer self-reports; benchmarks capture only one aspect of capability, and Anthropic concedes Opus 5.5 remains clearly stronger on complex, open-ended work requiring sustained judgment. Some third-party scores (GDPval-AA, AA-Briefcase, Chartography) were measured on pre-release or buggy versions and may be underestimates; GPT-5.6 Sol data substituted where GPT-6 Sol results were unpublished, and security evaluations note they cannot cover all potential risks.

[Source](https://www.anthropic.com/claude-sonnet-5-5)
