---
article_id: a51f9ad7d1108bf48fb1
source_content_hash: e054458d1b96c03cc6990d83cfa1d9fd26a44db8c3503197294342594ce0ecf6
source_summary_hash: 9c4e01520c06d8d20f17feaa38470187b73bed33d23377229cf61d7c9f29520a
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The KL penalty is therefore exactly the average entropy removed by
  watermarking.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 4e9e153cbf2edab1a88f82fc1870a9abf40aecb5273c89ca9903ff3b33803b7b
---

# textGrain technical report: Calibrating language-model text watermarks with an entropy budget

The report models text watermarking as an optimal-transport coupling between tokens and key-derived randomness, using a Gumbel-based cost and KL regularization, and proves that KL divergence from the independent distribution equals the average sampling entropy lost, allowing a budget β to control the randomness consumed by the embedded signal; its implementation reduces optimization dimensionality by partitioning the vocabulary into blocks, selecting a block, and sampling within it using the original relative probabilities. The solver alternates Sinkhorn updates with regularization-strength adjustments, corrects marginal distributions before sampling, and reports actual entropy loss and convergence status; the detector reconstructs scores from the text, key, and matching watermark configuration without requiring the generation model or entropy budget, counts only the first occurrence of each distinct context window, and calibrates false-positive rates with a Gamma distribution under idealized independence assumptions. The report also proves that shared-key speculative sampling preserves the target model’s watermarked output distribution under specified conditions, but supplies no empirical results on detection power, resistance to paraphrasing, or runtime acceleration; the average entropy guarantee does not apply to every fixed key or individual conditional distribution, and finite iterations may exceed the requested budget.

## Practical use

The objective function, numerical solution procedure, and detection statistic provide a basis for implementing text watermarks with adjustable sampling diversity. They support checks of actual entropy loss, marginal-distribution errors, and probabilistic consistency in speculative sampling while identifying assumptions that deployment calibration must verify.

## Evidence and limitations

The evidence consists primarily of mathematical derivations and conditional guarantees, with preservation of the full sequence distribution requiring stepwise conditional uniformity that repeated contexts may violate. False-positive rates under a fixed deployment key and finite precision require empirical calibration, and detection-power findings from other Gumbel watermarking methods cannot be directly transferred.

[Source](https://cdn.openai.com/pdf/e9508624-d767-41b6-a26d-e34ca798ada6/textgrain-entropy-calibrated-watermarking-for-language-model-text.pdf)
