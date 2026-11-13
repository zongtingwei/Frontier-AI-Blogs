---
article_id: 1579396051f8c5406e53
source_content_hash: 20e526bb6e62eddca72855dc3976ba87d5ed855508ccfe4c82015824ebb84007
source_summary_hash: 264307cce004477c63a0b600c6e94bef626fafda37f6b5c614da03f7f1fce450
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: 'The target is a realized-data association peak, not a hidden simulator
  constant: the strongest'
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 123e477bbd12c0c16c098d70614d4f2e483eb54951c1112c34c754ecedbf9c8d
---

# GeneBench-Pro report: Multi-parent QTL mapping through founder reconstruction

The report constructs a synthetic case with 120 recombinant inbred lines, eight founders, and 220 markers on two chromosomes to show why biallelic observations cannot directly identify founder origin: files are first aligned by marker ID and sorted by genetic-map position, then a multipoint hidden Markov model’s forward–backward algorithm estimates posterior founder-state probabilities while retaining neighboring-marker information and inference uncertainty. Initial inference identifies two markers with local allele-orientation anomalies, whose posterior mismatch rates of approximately 0.43 and 0.41 exceed the maximum of 0.0483 among the other markers; after correction and repeat inference, a scan treating batch as a fixed effect and kinship inferred from chromosome 2 as a random effect identifies chromosome 1 marker m1 053 at 48.635551 cM, with F5 as the high-effect founder and a likelihood-ratio statistic of 12.2358. Ablations yield 43.31 cM/F4 without orientation correction and 18.40 cM/F2 without batch adjustment; after founder reconstruction, orientation correction, and batch adjustment, ordinary least squares also recovers the same target, showing that the kinship random effect does not determine the final peak in this particular dataset realization.

## Practical use

The case provides an analysis and quality-control reference for multi-parent genetic mapping, showing how file alignment, founder-probability reconstruction, orientation-anomaly diagnosis, and batch-confounding checks change mapping results. Ablations distinguish necessary steps from modeling choices that are replaceable in this example.

## Evidence and limitations

Although the embedded task prompt claims a real experimental origin, the report’s data-generation section explicitly describes synthetic data, and the result is an adjusted association peak in this dataset realization rather than a causal locus independently validated in wet-lab experiments. The positional tolerance is ±3 cM and the founder label must match exactly; anomaly rates depend on HMM parameters, so neither this example’s thresholds nor its finding that the kinship term can be omitted should be directly generalized to other populations.

[Source](https://cdn.openai.com/pdf/genebench-pro/multiparent-qtl-mapping-founder-reconstruction.pdf)
