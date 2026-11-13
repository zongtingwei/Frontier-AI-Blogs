# GeneBench-Pro Case Study: Parent-Specific Recent Admixture Timing from Local Ancestry Tracts

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2b7283d929470bb7e102e15aa14121d444677c370faadfca5af9e8bb4b25093c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-06-26

This GeneBench-Pro case study tests whether a model can estimate parent-specific ancestry-A proportions and single-pulse admixture times from phased local-ancestry tracts in one recently admixed individual. Required data-driven QC includes removing low-confidence micro-tracts with identical coordinates but opposite ancestry labels on the two haplotypes (posterior<0.9 and low-complexity>0.8) as phasing artifacts, correcting chr3 A/B labels that are reversed relative to other chromosomes, distinguishing the parental haplotypes, and estimating time as t=J/(2Lp(1−p)) using the map-declared genome-wide length L=11.6 Morgans rather than approximately 10.95 Morgans of called tracts or approximately 11.15 Morgans of endpoint span. Reference truths are p=0.2734 and t=3.0378 for parent1, the lower-A parent, and p=0.7248 and t=6.0506 for parent2, the higher-A parent, with a proportion tolerance of 0.01 and respective time tolerances of 0.05 and 0.10; ablations show that skipping artifact QC, chr3 label correction, or parental ordering, or using a called-span denominator, produces out-of-tolerance answers, whereas posterior-weighted proportions and chr3 correction without merging same-ancestry flanks remain within tolerance.

## Practical use

The report demonstrates consequential conventions and diagnostics in local-ancestry analysis, including phasing artifacts, chromosome-specific label reversals, and map denominator selection. It can help readers implement a single-pulse admixture-time estimator, test workflow sensitivity to these pitfalls, and design scoring criteria for similar benchmarks.

## Evidence and limitations

The authors constructed a staged simulation with a fixed seed, planted micro-tracts, and a chr3 label reversal, rather than reporting a real end-to-end analysis. Estimates rely on a single-pulse model and one individual, so conclusions apply only to this setting; other real-data challenges, such as reference-panel selection and more complex admixture histories, were not evaluated.

[Source](https://cdn.openai.com/pdf/genebench-pro/parent-specific-ancestry-recent-admixture-timing.pdf)
