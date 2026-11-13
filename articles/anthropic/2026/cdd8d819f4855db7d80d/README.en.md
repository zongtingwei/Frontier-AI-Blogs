# Improving Fable 5's biology safeguards

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-07

The article describes an update to Fable 5's biology safety classifier: rewriting decision rules, consulting experts, and retraining to reduce benign health, education, and clinical questions from triggering fallback to Opus 5. Official testing put the reduction in biology-related fallbacks across product surfaces at roughly 85%; requests deemed dual-use in virology, toxicology, and molecular design still fall back, and at the time the model still could not be used for professional biological research or drug development.

## Practical use

The piece helps users understand how model fallback relates to safety classifiers and offers a reference for research access governance: refining the boundaries of benign tasks while building trusted access channels for exploring high-risk capabilities.

## Evidence and limitations

The 85% figure measures the reduction in biology-related fallbacks, not an equivalent gain in accuracy or safety. The article gives no detailed test samples or false-negative metrics and acknowledges false positives will still occur.

[Source](https://www.anthropic.com/news/improving-fable-5-s-biology-safeguards)
