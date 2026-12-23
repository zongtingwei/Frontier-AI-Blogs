# Claude Opus 5.6 and Claude Sonnet 5.6

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-12-21

Anthropic released Claude Opus 5.6 and Sonnet 5.6 at the same prices as their predecessors. Opus 5.6 shows notable gains over Opus 5.5 in vision and spatial perception, coding, and scientific research, scoring 57.6% vs 47.3% on FrontierCode 2.0; Sonnet 5.6 becomes the default model on the Free plan and found 94% of planted errors while auditing a 540-page document, up from 65% for Sonnet 5.5. On safety, Opus 5.6 was determined to reach the biological capability threshold CB-2 without safeguards, triggering classifiers for biology, cybersecurity, cryptography, and LLM pretraining research that redirect requests to an older model; Sonnet 5.6 did not reach CB-2 and has no LLM pretraining research classifier, its cybersecurity classifier matches the previous Opus 5.5/Sonnet 5.5, and its biology safeguards are the first applied to a Sonnet model.

## Practical use

Readers get the two models' concrete benchmark scores across coding, vision, legal, and medical tasks compared with predecessors and competitors, API pricing and Fast mode details, plus the scope of restrictions where biology, cryptography, and LLM pretraining research requests are blocked or redirected—useful for choosing a model and avoiding misfires.

## Evidence and limitations

Benchmark results are officially self-reported or internally evaluated (CVE Rediscovery was run with safeguards off, RoboDojo Sim is vendor self-testing), and early tester feedback is company-reported and independently unverifiable. The safety classifiers are conservative and may misblock legitimate requests; the company says it will narrow the safeguards as false positives decline.

[Source](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)
