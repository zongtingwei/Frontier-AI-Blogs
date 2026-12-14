# Improving Fable 5's biology safeguards

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

Anthropic describes updates to Claude Fable 5's biology safety classifier: rewriting the classifier's rule file (constitution), updating training data, and retraining it to greatly reduce false triggers on benign biology requests. Official testing shows biology-related fallbacks (requests routed to the weaker Opus 5) dropped by roughly 85%. Everyday health and education questions (such as interpreting lab results or understanding symptoms) will get more support, while dual-use specialist biology and drug development requests in virology, toxicology, and molecular design remain blocked.

## Practical use

Helps users understand when Fable 5 biology queries will work and when requests will still be downgraded to Opus 5, useful for expectation-setting in medical and educational contexts and for understanding the false positive/false negative trade-off and constitution-style rule tuning.

## Evidence and limitations

The 85% reduction figure comes from Anthropic's own reported tests and has not been independently verified; dual-use requests remain blocked, and the model was not yet usable for professional biology research or drug development. Capability and threat assessments mentioned in the post are all official self-reported conclusions.

[Source](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
