# Claude Fable 5 and Claude Mythos 5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-09

Anthropic released Claude Fable 5, a Mythos-class model for general users, and Claude Mythos 5, built on the same base but aimed at cyberdefenders in Project Glasswing with some cyber protections removed. Fable 5 includes safety classifiers that route requests touching cybersecurity, biochemistry, and model distillation to Claude Opus 4.8, with the vendor stating over ~95% of sessions avoid fallback. Benchmark claims cover software engineering, knowledge work, vision, and long context, plus company-reported cases: Stripe's migration of a 50-million-line Ruby codebase, ~10x faster internal protein design, and Mythos 5 independently completing a single-cell genomics study across 138 species. Pricing is $10 per million input tokens and $50 per million output tokens.

## Practical use

Useful for understanding the release scope, the safety classifier's coverage areas (cyberattacks, biochemistry, distillation), the 30-day data retention policy, and phased subscription availability; relevant for assessing Mythos-class model safeguards and false-positive tradeoffs.

## Evidence and limitations

Performance figures are mostly company self-reported (Stripe, IMC, Hebbia) or vendor internal evaluations. Protein design candidates and molecular biology hypotheses are early-stage with only one hypothesis independently corroborated and no clinical outcomes; the genomics results are planned for publication but not yet published; classifier evaluations did not include attempts to evade protections, and the UK AISI made progress on generic jailbreaks during a brief test.

[Source](https://www.anthropic.com/news/claude-fable-5-mythos-5)
