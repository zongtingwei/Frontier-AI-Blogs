# GeneBench-Pro Case Study: Estimating Wright–Fisher Selection Coefficients under Ancient-DNA Error

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/d0af059c538232b17b1195b290ae308170f19fb04728964131f9788396ea6e17.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

This GeneBench-Pro case asks for the positive selection coefficient s of the more strongly selected of two haploid loci, given ancient-DNA allele-frequency time series across generations, a variant-direction table, and a time-varying effective population-size schedule, Ng. The solution first uses outgroup polarization to identify the derived allele—here the outgroup equals ALT, making REF=C derived—then combines the reported mean sequencing error of 0.16 with an approximately 1% instrument-error floor to reconstruct asymmetric errors e_da=0.31 and e_ad=0.01 from C→T ancient-DNA damage, and finally fits a Wright–Fisher hidden Markov model using the forward algorithm for maximum-likelihood estimation of s, yielding ŝA=0.101255 and ŝB=0.024774, with the released answer being locus A and s=0.101256 within a tolerance of 0.020. A complete ablation table shows failures from incorrect polarization, symmetric errors, no error correction, and trend shortcuts including terminal frequency 0.672, linear slope 0.009804, and logit regression 0.046168; the simulator used generating parameters sA=0.10 and sB=0.05, the specified Ng schedule of 350/130/300/100, and fixed read depths, including missing data from zero depth at generation 36.

## Practical use

The case demonstrates the full workflow for selection inference from ancient-DNA allele-frequency time series: outgroup polarization, reconstruction of directional damage errors, and Wright–Fisher HMM maximum-likelihood estimation. Its numerical ablations of common shortcuts provide a reference for teaching and evaluation design for similar inference methods.

## Evidence and limitations

The case uses simulated data with known parameters and schedules, and the 0.31/0.01 error decomposition is reconstructed from released evidence and applies only to C/T variants under the specified mean error. Estimates are finite-sample MLEs whose correspondence to the true generating parameters is specific to this build; the report explicitly identifies them as estimator outputs rather than the original parameters.

[Source](https://cdn.openai.com/pdf/genebench-pro/noisy-ancient-dna-selection-time-series.pdf)
