---
article_id: fbde5a42df75bab83f07
source_content_hash: fb13770563c4268c6ad591e5f45a77c2680a58be227f066180b1e333a6af45bd
source_summary_hash: 103af075a0f8fced518f8e72893c5feca412c4f997fe91f71944f60e42b85caf
generated_at: '2026-11-13T15:23:55+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Stage 3 fits a hidden Markov model in which unobserved haploid allele
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:38:21+00:00'
  input_hash: 70f5fb54f5353fd8808763832a5c201d6692bd23ecd1589935256aded590d418
---

# GeneBench-Pro Case Study: Estimating Wright–Fisher Selection Coefficients under Ancient-DNA Error

This GeneBench-Pro case asks for the positive selection coefficient s of the more strongly selected of two haploid loci, given ancient-DNA allele-frequency time series across generations, a variant-direction table, and a time-varying effective population-size schedule, Ng. The solution first uses outgroup polarization to identify the derived allele—here the outgroup equals ALT, making REF=C derived—then combines the reported mean sequencing error of 0.16 with an approximately 1% instrument-error floor to reconstruct asymmetric errors e_da=0.31 and e_ad=0.01 from C→T ancient-DNA damage, and finally fits a Wright–Fisher hidden Markov model using the forward algorithm for maximum-likelihood estimation of s, yielding ŝA=0.101255 and ŝB=0.024774, with the released answer being locus A and s=0.101256 within a tolerance of 0.020. A complete ablation table shows failures from incorrect polarization, symmetric errors, no error correction, and trend shortcuts including terminal frequency 0.672, linear slope 0.009804, and logit regression 0.046168; the simulator used generating parameters sA=0.10 and sB=0.05, the specified Ng schedule of 350/130/300/100, and fixed read depths, including missing data from zero depth at generation 36.

## Practical use

The case demonstrates the full workflow for selection inference from ancient-DNA allele-frequency time series: outgroup polarization, reconstruction of directional damage errors, and Wright–Fisher HMM maximum-likelihood estimation. Its numerical ablations of common shortcuts provide a reference for teaching and evaluation design for similar inference methods.

## Evidence and limitations

The case uses simulated data with known parameters and schedules, and the 0.31/0.01 error decomposition is reconstructed from released evidence and applies only to C/T variants under the specified mean error. Estimates are finite-sample MLEs whose correspondence to the true generating parameters is specific to this build; the report explicitly identifies them as estimator outputs rather than the original parameters.

[Source](https://cdn.openai.com/pdf/genebench-pro/noisy-ancient-dna-selection-time-series.pdf)
