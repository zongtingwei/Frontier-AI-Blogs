# textGrain technical report: Calibrating language-model text watermarks with an entropy budget

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/206e7345bb7d73fe98cf1d560df4cdd8f41b4e9125e98cda22d057c34e7bced8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-10-05

The report models text watermarking as an optimal-transport coupling between tokens and key-derived randomness, using a Gumbel-based cost and KL regularization, and proves that KL divergence from the independent distribution equals the average sampling entropy lost, allowing a budget β to control the randomness consumed by the embedded signal; its implementation reduces optimization dimensionality by partitioning the vocabulary into blocks, selecting a block, and sampling within it using the original relative probabilities. The solver alternates Sinkhorn updates with regularization-strength adjustments, corrects marginal distributions before sampling, and reports actual entropy loss and convergence status; the detector reconstructs scores from the text, key, and matching watermark configuration without requiring the generation model or entropy budget, counts only the first occurrence of each distinct context window, and calibrates false-positive rates with a Gamma distribution under idealized independence assumptions. The report also proves that shared-key speculative sampling preserves the target model’s watermarked output distribution under specified conditions, but supplies no empirical results on detection power, resistance to paraphrasing, or runtime acceleration; the average entropy guarantee does not apply to every fixed key or individual conditional distribution, and finite iterations may exceed the requested budget.

## Practical use

The objective function, numerical solution procedure, and detection statistic provide a basis for implementing text watermarks with adjustable sampling diversity. They support checks of actual entropy loss, marginal-distribution errors, and probabilistic consistency in speculative sampling while identifying assumptions that deployment calibration must verify.

## Evidence and limitations

The evidence consists primarily of mathematical derivations and conditional guarantees, with preservation of the full sequence distribution requiring stepwise conditional uniformity that repeated contexts may violate. False-positive rates under a fixed deployment key and finite precision require empirical calibration, and detection-power findings from other Gumbel watermarking methods cannot be directly transferred.

[Source](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf)
