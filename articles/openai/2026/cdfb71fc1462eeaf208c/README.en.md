# GeneBench-Pro Case Study: SV-masked Hi-C Loop-strength Estimation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/369c32605e918a89f8d9caf8c9a19efb1f954df7e93692a9f62b197464d32d46.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

This GeneBench-Pro task provides contact matrices described as coming from real experiments for 24 chr8 Hi-C bins at 20 kb resolution, additional 40 kb files, bin annotations, and minimal instructions, and asks analysts to estimate case and control loop strength at the 20 kb interaction (8,17) as the mean log2(observed/expected) across replicates in each condition and the difference between those means. The three-stage reference solution masks low-mappability bins (m<0.6; bins 10 and 11) and the case-specific structural-variant stripe (bins 9–12 × 15–18), fits a negative-binomial GLM background with replicate intercepts, condition-specific GC and distance-decay terms, a restriction-site term, and fixed dispersion α=1/18, and scores the target pixel at 20 kb resolution. Reference values are case=1.8808, control=−0.5186, and delta=2.3993, with tolerance ±0.020; a complete ablation table exposes shortcut failures, with delta estimates of 3.4160 from raw counts, 2.1892 without SV masking, 2.3066 with pooled GC effects, 2.6705 with pooled distance decay, and 0.9517 when scoring on the 40 kb surface, while dispersion sensitivity tests over size 9–36 yield a maximum field error of 0.0073.

## Practical use

The report traces the background-modeling decisions needed for loop-strength estimation: raw counts do not normalize themselves, low-mappability and SV-stripe pairs must be masked before background fitting, GC and distance decay require condition-specific modeling, and quantification must return to 20 kb resolution. Its ablation table supports workflow and benchmark design, and the supplied statsmodels GLM and residual-slope diagnostic code can be reused directly.

## Evidence and limitations

Although the report says the data come from real experiments, it describes their generation as a simulation with negative-binomial sampling, constructed artifacts, and known true loop-gain parameters; the reference solution, tolerances, and fixed dispersion are benchmark conventions rather than universal defaults. Findings concern one target interaction and the synthetic artifact structure in this case, and do not constitute a general evaluation of other Hi-C datasets or methods.

[Source](https://cdn.openai.com/pdf/genebench-pro/chromatin-loop-strength-structural-variant-mapping-artifact-masking.pdf)
