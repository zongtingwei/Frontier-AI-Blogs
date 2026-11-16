# Fable 5 updates its biosafety classifier to reduce model downgrades

[Anthropic blogs](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

Anthropic says it rewrote the rules for Fable 5's biosafety classifier, clarified the boundaries of harmless uses, and updated its training data using internal and external expert feedback before retraining it. The company reports that the update reduced model downgrades triggered by biology-related requests by about 85% in its cross-product tests, with fewer downgrades expected for everyday health, education, and some clinical tasks. At the time, requests deemed dual-use in areas such as virology, toxicology, and molecular design were still routed to Opus 5, while specialized biological research and drug development remained restricted.

## Practical use

The post helps users understand which scenarios are expected to see fewer downgrades and which requests remain restricted. It also offers a design reference for reducing safety-classifier false positives through more precise rules and retraining.

## Evidence and limitations

The roughly 85% reduction comes from company testing, and the supplied text does not detail the test methods, so it does not establish improved medical accuracy or clinical outcomes. The classifier still produces false positives, these scenarios are not guaranteed to avoid downgrades, and access pathways for trusted research remain a future development direction.

[Source](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
