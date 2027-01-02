# Introducing Claude Opus 5: a near-frontier everyday model at half the price of Fable 5

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-07-24

Anthropic released Claude Opus 5, priced the same as its predecessor Opus 4.8 ($5 per million input tokens, $25 per million output tokens) while approaching the frontier intelligence of Claude Fable 5 at roughly half the price. Vendor benchmarks show it leading on software engineering and knowledge tasks such as Frontier-Bench, CursorBench, ARC-AGI 3, Zapier AutomationBench, and OSWorld 2.0, outperforming Opus 4.8 by 10.2 and 7.7 percentage points on organic chemistry and protein tasks, though it remains significantly behind Mythos 5 on cybersecurity exploitation, and biology and offensive cyber capabilities were not advanced to the frontier. The post reports cases of the model verifying its own work and building test tools autonomously, describes a behavioral audit calling it the most aligned model to date with the lowest deception rate, and notes cyber classifiers are expected to intervene about 85% less than for Fable 5, with blocked requests defaulting to Opus 4.8 and a Cyber Verification Program offering a less restricted version for enterprises.

## Practical use

Helps developers and enterprises understand Opus 5's pricing, benchmark results, the effect of effort settings on cost and performance, Fast mode (about 2.5x speed at double the price), and API auto-fallback beta features, aiding model selection and safe fallback configuration.

## Evidence and limitations

All performance and alignment conclusions are vendor-reported benchmarks and early customer feedback without independent third-party verification; the ~85% reduction in classifier interventions is an expectation based on testing. Life science evaluations cover only structural biology, organic chemistry, and bioinformatics, and long-running autonomous research tasks remain clearly limited.

[Source](https://www.anthropic.com/news/claude-opus-5)
