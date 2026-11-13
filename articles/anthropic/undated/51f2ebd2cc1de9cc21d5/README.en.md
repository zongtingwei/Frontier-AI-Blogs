# Circuits Updates - September 2024

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/undated.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: Date not specified

This research update covers two preliminary explorations. The team combined weight analysis, independent component analysis, ablation, and attribution methods in an eighteen-layer model to reproduce successor attention heads that promote sequence progression such as numbers and dates, though rankings across methods did not fully agree. A second experiment added synthetic biosafety data when training sparse autoencoders on Claude 3 Sonnet, causing the model to learn features more specific to dangerous biological behaviors, suggesting targeted sampling may improve feature coverage.

## Practical use

Offers a multi-method cross-validation approach for analyzing attention head function, and an experimental reference for researchers seeking safety-related features in a targeted way.

## Evidence and limitations

The authors explicitly frame the results as preliminary, lab-discussion-level findings; the successor heads' uses in natural contexts are not yet sufficiently validated, and improved feature coverage does not equal improved real-world safety protection.

[Source](https://transformer-circuits.pub/2024/september-update/index.html)
