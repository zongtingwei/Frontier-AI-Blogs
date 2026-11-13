---
article_id: cdfb71fc1462eeaf208c
source_content_hash: 40d93f6e3c27f3ca2b4b11c0fe76d3ec8f4fe66b85bb67e0a7e0b91c0fc942b2
source_summary_hash: 8408e2fbe912a88121c7125d4d4392bf787710e890cb64f239f133e77dfafd8a
generated_at: '2026-11-13T15:24:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: mask low-mappability and structural-variant (SV) stripe pairs, learn
  a condition-specific GC
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: bf41eecb69fa94f5d80e5327817a65ccdeb13924ffdd8522d4f9a8b4c2335efd
---

# GeneBench-Pro Case Study: SV-masked Hi-C Loop-strength Estimation

This GeneBench-Pro task provides contact matrices described as coming from real experiments for 24 chr8 Hi-C bins at 20 kb resolution, additional 40 kb files, bin annotations, and minimal instructions, and asks analysts to estimate case and control loop strength at the 20 kb interaction (8,17) as the mean log2(observed/expected) across replicates in each condition and the difference between those means. The three-stage reference solution masks low-mappability bins (m<0.6; bins 10 and 11) and the case-specific structural-variant stripe (bins 9–12 × 15–18), fits a negative-binomial GLM background with replicate intercepts, condition-specific GC and distance-decay terms, a restriction-site term, and fixed dispersion α=1/18, and scores the target pixel at 20 kb resolution. Reference values are case=1.8808, control=−0.5186, and delta=2.3993, with tolerance ±0.020; a complete ablation table exposes shortcut failures, with delta estimates of 3.4160 from raw counts, 2.1892 without SV masking, 2.3066 with pooled GC effects, 2.6705 with pooled distance decay, and 0.9517 when scoring on the 40 kb surface, while dispersion sensitivity tests over size 9–36 yield a maximum field error of 0.0073.

## Practical use

The report traces the background-modeling decisions needed for loop-strength estimation: raw counts do not normalize themselves, low-mappability and SV-stripe pairs must be masked before background fitting, GC and distance decay require condition-specific modeling, and quantification must return to 20 kb resolution. Its ablation table supports workflow and benchmark design, and the supplied statsmodels GLM and residual-slope diagnostic code can be reused directly.

## Evidence and limitations

Although the report says the data come from real experiments, it describes their generation as a simulation with negative-binomial sampling, constructed artifacts, and known true loop-gain parameters; the reference solution, tolerances, and fixed dispersion are benchmark conventions rather than universal defaults. Findings concern one target interaction and the synthetic artifact structure in this case, and do not constitute a general evaluation of other Hi-C datasets or methods.

[Source](https://cdn.openai.com/pdf/genebench-pro/chromatin-loop-strength-structural-variant-mapping-artifact-masking.pdf)
