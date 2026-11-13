---
article_id: d04c02dd37675ce29535
source_content_hash: 50fa997b967795025fb99c056ba45013778642fe43ae7a005b3a12457805743f
source_summary_hash: d05e1925182182ad40a656888c832a898bb51f54b3f203efb8e20228887452ab
generated_at: '2026-11-13T15:24:04+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: the ancestry-A fraction and single-pulse admixture time for the lower-A
  parental haplotype
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:38:21+00:00'
  input_hash: fd1fd047ea6a52be3ab8da0a5dfb5cea7776b57e41fa273272a61f3b2ffca136
---

# GeneBench-Pro Case Study: Parent-Specific Recent Admixture Timing from Local Ancestry Tracts

This GeneBench-Pro case study tests whether a model can estimate parent-specific ancestry-A proportions and single-pulse admixture times from phased local-ancestry tracts in one recently admixed individual. Required data-driven QC includes removing low-confidence micro-tracts with identical coordinates but opposite ancestry labels on the two haplotypes (posterior<0.9 and low-complexity>0.8) as phasing artifacts, correcting chr3 A/B labels that are reversed relative to other chromosomes, distinguishing the parental haplotypes, and estimating time as t=J/(2Lp(1−p)) using the map-declared genome-wide length L=11.6 Morgans rather than approximately 10.95 Morgans of called tracts or approximately 11.15 Morgans of endpoint span. Reference truths are p=0.2734 and t=3.0378 for parent1, the lower-A parent, and p=0.7248 and t=6.0506 for parent2, the higher-A parent, with a proportion tolerance of 0.01 and respective time tolerances of 0.05 and 0.10; ablations show that skipping artifact QC, chr3 label correction, or parental ordering, or using a called-span denominator, produces out-of-tolerance answers, whereas posterior-weighted proportions and chr3 correction without merging same-ancestry flanks remain within tolerance.

## Practical use

The report demonstrates consequential conventions and diagnostics in local-ancestry analysis, including phasing artifacts, chromosome-specific label reversals, and map denominator selection. It can help readers implement a single-pulse admixture-time estimator, test workflow sensitivity to these pitfalls, and design scoring criteria for similar benchmarks.

## Evidence and limitations

The authors constructed a staged simulation with a fixed seed, planted micro-tracts, and a chr3 label reversal, rather than reporting a real end-to-end analysis. Estimates rely on a single-pulse model and one individual, so conclusions apply only to this setting; other real-data challenges, such as reference-panel selection and more complex admixture histories, were not evaluated.

[Source](https://cdn.openai.com/pdf/genebench-pro/parent-specific-ancestry-recent-admixture-timing.pdf)
