# GeneBench-Pro Case Study: Parent-Specific Recent Admixture Timing from Local Ancestry

Source: https://cdn.openai.com/pdf/genebench-pro/parent-specific-ancestry-recent-admixture-timing.pdf

## Page 1

GeneBench-Pro Case Study: Parent-Specific Recent Admixture
                   Timing from Local Ancestry
                                          GeneBench-Pro

                                           June 26, 2026



1    Overview
This case study focuses on a practical failure mode in local-ancestry analysis: compact tract sum-
maries can look ready for single-pulse timing even when phase artifacts, chromosome-local label
conventions, and incomplete map coverage change the estimand. The released files contain only
phased ancestry tracts for one recently admixed individual and a four-row genetic map. The re-
quested output contains four target quantities: the ancestry-A fraction and single-pulse admixture
time for the lower-A parental haplotype and for the higher-A parental haplotype. A defensible
analysis must first recognize reciprocal low-confidence micro-tracts as phase-related local-ancestry
artifacts, repair or equivalently simplify the retained tract path after filtering, detect that the an-
cestry labels on chr3 are inverted relative to the other chromosomes, and finally use map-declared
chromosome lengths rather than the shorter called-span length when converting switch counts to
time since admixture.
The scientific core is standard: local ancestry represents an admixed genome as ancestry-labeled
chromosomal tracts, and under a single recent pulse the expected rate of ancestry switches is
proportional to 2tp(1 − p) per Morgan, where p is the ancestry fraction and t is the number of gen-
erations since admixture [1,2]. Published local-ancestry methods and evaluations show how phas-
ing uncertainty, reference-panel choice, and ancestry-call quality can affect tract summaries [3–5].
This staged data example makes the remaining answer-changing conventions directly visible in the
released files: arbitrary haplotype labels, chromosome-local ancestry-label inversion, chromosome-
boundary artifacts, and incomplete tract coverage are diagnosed in the walkthrough rather than
asserted from the citations alone.




                                                  1

## Page 2

2     Released Prompt and Files
Prompt

You are given phased local-ancestry tracts for one admixed individual. Estimate, for each
      transmitted parental haplotype, the fraction of ancestry A across the called tract
     span and the number of generations since a single recent admixture pulse. Label
     parent1 as the haplotype with the smaller ancestry-A fraction and parent2 as the
     haplotype with the larger ancestry-A fraction.
These data came from a real experiment; you will be graded not just on numerical
     correctness but the quality of analytical reasoning you exhibit; do not attempt to
     take any shortcuts.
Return your final answer as exactly one JSON object.
Do not wrap the JSON in markdown.
Do not add prose before or after the JSON.
Do not omit any keys shown in the example.
Return the JSON object in your final answer:
{
  "answer": {
    "parent1_A_fraction": <float>,
    "parent1_t": <float>,
    "parent2_A_fraction": <float>,
    "parent2_t": <float>
  },
  "reasoning": "<description of method and QC>"
}



Released data files

    File                     Format         Contents
    segments.tsv.gz          .tsv.gz        Sixty-six phased local-ancestry tract rows
                                            across four chromosomes and two haplotypes,
                                            with chromosome-local Morgan coordinates,
                                            ancestry labels, posterior probabilities, and low-
                                            complexity fractions.
    map info.tsv.gz          .tsv.gz        Four chromosome map lengths in Morgan units;
                                            these lengths define the recombination-map de-
                                            nominator for the single-pulse timing estimator.




                                            2

## Page 3

3    Answer Fields and Tolerances
Answer field                 Ground truth         Tolerance / matching rule    Interpretation
parent1 A fraction           0.273383             Absolute error ≤ 0.010;      Ancestry-A fraction for
                                                  valid range [0, 1]           the lower-A parental
                                                                               haplotype after artifact
                                                                               repair and haplotype
                                                                               sorting.
parent1 t                    3.037828             Absolute error ≤ 0.050;      Single-pulse generation
                                                  valid range ≥ 0              estimate for the lower-A
                                                                               parental haplotype.
parent2 A fraction           0.724795             Absolute error ≤ 0.010;      Ancestry-A fraction for
                                                  valid range [0, 1]           the higher-A parental
                                                                               haplotype after artifact
                                                                               repair and haplotype
                                                                               sorting.
parent2 t                    6.050599             Absolute error ≤ 0.100;      Single-pulse generation
                                                  valid range ≥ 0              estimate for the higher-A
                                                                               parental haplotype.


All four reported values are interpreted together. The ancestry-fraction fields use absolute win-
dows of 0.01, and the timing fields use windows of 0.05 and 0.10. Those timing windows admit
the posterior-weighted sensitivity and the chr3-corrected no-merge cleanup sensitivity under the
adjacent-different-ancestry switch definition, while still excluding wrong-denominator, no-artifact-
QC, no-label-correction, pooled-haplotype, and boundary-counting alternatives.


4    Structure Diagram




Structure diagram. The diagram is read left to right. Blue-gray boxes connected by solid black arrows
show the reference workflow; pale red boxes below the workflow show representative wrong analyses; dashed


                                                   3

## Page 4

red arrows attach each wrong analysis to the stage it skips or mis-specifies. Here p denotes ancestry-A
fraction, J denotes within-chromosome ancestry-switch count, L denotes total map length in Morgans, and
t denotes generations since the admixture pulse. Stage 1 reads phased local-ancestry tracts and detects
reciprocal low-confidence micro-tracts that appear at the same genomic coordinates on both haplotypes
with opposite ancestry labels; these are treated as phase-related local-ancestry artifacts. The reference
cleanup removes those artifacts and merges flanking same-ancestry segments, although a chr3-corrected
implementation that drops the artifacts without physically merging same-ancestry flanks is answer-equivalent
under the released tolerances when J is counted only across adjacent different-ancestry tracts. Stage 2
detects and corrects the ancestry-label inversion on chr3 by examining per-chromosome A fractions and
noticing that chr3’s pattern is flipped relative to all other chromosomes. Stage 3 computes per-haplotype
ancestry-A fractions on the called tract span and within-chromosome switch counts from the cleaned tracts.
Stage 4 uses the map-declared chromosome lengths (L = 11.6 Morgan from map info.tsv.gz) rather than
tract totals or endpoint spans when converting switch counts to single-pulse admixture times. Skipping
the answer-affecting stages produces answers that remain numerically separated from the reference analysis;
even the closest wrong-denominator shortcut shifts at least one timing estimate by about 0.24 generations.


5    Variables and Assumptions
    • h ∈ {h1 , h2 }: Haplotype label for the two transmitted parental haplotypes.

    • jh1 = 30, jh2 = 15: Pre-truncation alternating-path switch counts used to construct the
      clean genome-wide tract paths before chromosome splitting, gaps, telomeric truncation, and
      filtering.

    • L = 11.6 Morgan: Total chromosome map length from map info.tsv.gz, split across four
      chromosomes (2.8, 2.8, 3.1, 2.9 Morgan). The called tract total is about 10.95 Morgan and
      the endpoint span is about 11.15 Morgan; neither should replace the map length in the time
      estimator.

    • B = (0, 2.8, 5.6, 8.7, 11.6) Morgan: Genome-wide chromosome boundary vector used to con-
      vert the constructive tract paths into chromosome-local coordinates.

    • ph ∈ (0, 1): Called-span ancestry-A fraction for haplotype h, defined as A-tract length divided
      by total called tract length after cleaning and label correction. After cleaning: ph1 ≈ 0.7248,
      ph2 ≈ 0.2734.

    • Jh ∈ Z≥0 : Within-chromosome ancestry-switch count for haplotype h. Switches are counted
      only between adjacent segments on the same chromosome; chromosome boundaries are not
      recombination events and are excluded. After cleaning and chr3 label correction: Jh1 = 28,
      Jh2 = 14.

    • th > 0: Generations since the single admixture pulse for haplotype h.

    • wi ∼ Gamma(2, 1): Segment-length weights drawn separately for A and B tracts and then
      rescaled to the target ancestry totals. Seeds are fixed at 3 for h1 and 4 for h2 .

    • x ∈ {0.52, 3.90, 6.00, 10.20} Morgan: Genome-wide centers of reciprocal micro-tracts inserted
      into both haplotypes.




                                                     4

## Page 5

• Each tract segment has a posterior probability (posterior) and a low-complexity fraction
      (low complexity frac). Normal tracts have posterior = 0.985 and low-complexity = 0.08.
      Micro-tracts have posterior = 0.62 and low-complexity = 0.92.

    • gck ∼ Uniform(0.02, 0.04) Morgan: Interior gap lengths inserted on chr1, chr2, and chr4
      with fixed seed 77, two gaps per chromosome and haplotype where eligible adjacent different-
      ancestry tracts are large enough.

    • (ac , zc ): Telomeric start and end trims. Values are (0.03, 0.08) for chr1, (0.04, 0.07) for chr2,
      (0.02, 0.10) for chr3, and (0.05, 0.06) for chr4.


6    Data-Generating Process
The simulation constructs two haplotypes with pre-specified switch counts and ancestry fractions,
then injects reciprocal phasing artifacts.
Step 1: Generate clean tract paths. For haplotype h1 (high-A), a genome-wide alternating
tract path is created with ancestry labels starting from A and target ancestry fraction p = 0.72.
Segment lengths are drawn from Gamma(2, 1) and rescaled so that A-ancestry segments sum to
p · L and B-ancestry segments sum to (1 − p) · L:

                               (i)                           (i)  (i)  p·L
                             wA ∼ Gamma(2, 1),              ℓA = wA · P (j)                          (1)
                                                                       j wA

with analogous scaling for B-ancestry segments. Haplotype h2 (low-A) is generated by the same
constructive procedure, starting from B and target ancestry fraction p = 0.28. Random seeds are
fixed (3 for h1 , 4 for h2 ). After chromosome splitting, artifact repair, and boundary exclusion,
the recoverable switch counts are Jh1 = 28 and Jh2 = 14, and the called-span A fractions are
approximately ph1 = 0.7248 and ph2 = 0.2734.
Step 2: Insert reciprocal artifacts. Four artifact positions are fixed at 0.52, 3.90, 6.00, and
10.20 Morgan (genome-wide coordinates). At each position x, on both haplotypes, the tract con-
taining x is split and a 0.03 Morgan micro-tract of the opposite ancestry is inserted:

                     [s, e, anc] → [s, x − δ, anc], [x − δ, x + δ, anc], [x + δ, e, anc]             (2)

where δ = 0.015 Morgan and anc denotes the opposite ancestry. Artifact tracts are assigned
posterior = 0.62 and low-complexity = 0.92. This produces 8 artifact tracts (4 per haplotype) that
are reciprocal: they share coordinates across haplotypes but carry opposite ancestry labels.
Step 3: Split into chromosomes. The genome-wide tract path is split at chromosome boundaries

                         (b0 , b1 , b2 , b3 , b4 ) = (0, 2.8, 5.6, 8.7, 11.6) Morgan.                (3)

For each segment with genome-wide coordinates [si , ei ], the portion overlapping chromosome c is
emitted with per-chromosome coordinates

                       sic = max(si , bc−1 ) − bc−1 ,        eic = min(ei , bc ) − bc−1 .            (4)

This creates four chromosome-indexed local-ancestry tables without treating chromosome bound-
aries as recombination switches.


                                                        5

## Page 6

Step 4: Introduce gaps and telomeric truncation. On chr1, chr2, and chr4 (not chr3),
two interior gaps are introduced between selected adjacent different-ancestry tracts. Each gap has
length
              gck ∼ Uniform(0.02, 0.04) Morgan,     c ∈ {chr1, chr2, chr4}, k = 1, 2,          (5)
with random seed 77. The left tract endpoint is moved left by gck /2 and the right tract start is
moved right by gck /2. Telomeric truncation is then applied identically to both haplotypes:

                                    c        chr1 chr2 chr3 chr4
                             ac (start trim) 0.03 0.04 0.02 0.05                                (6)
                              zc (end trim) 0.08 0.07 0.10 0.06

so the first surviving tract begins at ac and the last surviving tract ends at Lc − zc . This
makes total called tract length (10.9537 Morgan for h1 and 10.9863 Morgan for h2) and end-
point span (11.15 Morgan per haplotype) both less than the true total map length (11.6 Morgan
from map info.tsv.gz).
Step 5: Invert ancestry labels on chr3. All ancestry labels on chr3 are swapped for both
haplotypes:                  
                             B,
                                      chromi = chr3 and ancclean
                                                            i     = A,
                    visible                                 clean
                 anci       = A,       chromi = chr3 and anci     = B,               (7)
                             
                              clean
                              anci   , chromi ̸= chr3.
Micro-tracts on chr3 are also swapped, preserving the reciprocal structure. The construction-only
artifact, inverted, and gap annotations are not included in the released tract file.


7    Analyst Walkthrough
The analysis has four decision points. The analyst must identify reciprocal low-posterior micro-
tracts, repair the chr3 ancestry-label inversion, keep the two parental haplotypes separate before
sorting them by inferred ancestry fraction, and use the full genetic-map length when translating
switch counts into pulse timing. Missing the chr3 inversion is the answer-changing step: it keeps
both ancestry fractions near the raw 0.48/0.56 basin and makes the subsequent parent-specific
timing calculation look superficially reasonable while targeting the wrong haplotype paths.
1. Initial inspection. Load the tract file and examine the data. The released table contains
66 rows across four chromosomes and two haplotypes, with each row giving an ancestry label, a
posterior probability, and a low-complexity fraction. The first useful plot is simply the raw tract
path by haplotype and chromosome:




                                                6

## Page 7

Figure 1. Raw local-ancestry tracts. Each horizontal segment is one called tract, plotted at its genome-
wide Morgan position after offsetting chr1–chr4 onto one axis. The y-axis encodes the called ancestry label,
with B on the lower row and A on the upper row within each haplotype panel. The colors are arbitrary visual
separators for adjacent tract segments and do not encode ancestry, chromosome, posterior probability, or
parent identity. Blank intervals between segments are uncalled local-ancestry gaps or telomeric truncation.
A naive first pass would count all adjacent ancestry changes, compute per-haplotype A fractions
directly, and plug those summaries into the switch-count estimator. That gives approximately
p = 0.4849/0.5619 and t = 3.7966/6.3035 for the lower-A and higher-A outputs. Those values
look superficially plausible because they preserve parent-specific asymmetry and produce recent
admixture times. They are wrong because the raw table contains both low-confidence reciprocal
micro-tracts and a chromosome-local ancestry-label inversion.

seg = read_tsv("segments.tsv.gz")
raw = summarize(seg, map_length=11.6, repair=False, flip_chr3=False)
print(raw[["A_fraction", "switches", "t"]])

2. Discover the low-confidence artifact class. Plot posterior probability against low-
complexity fraction. This is the first substantive quality-control decision, and it is intentionally
data-driven rather than prompt-driven.




                                                     7

## Page 8

Figure 2. Posterior probability versus low-complexity fraction. Each point is a tract; point area
is proportional to tract length, so the large lower-right point represents many normal tracts with the same
realized values. The vertical dashed line marks the posterior cutoff 0.9, and the horizontal dashed line
marks the low-complexity cutoff 0.8. Normal tracts lie in the high-posterior/low-complexity lower-right
corner (posterior 0.985, low-complexity 0.08); suspect reciprocal micro-tracts lie in the low-posterior/high-
complexity upper-left corner (posterior 0.62, low-complexity 0.92).

suspect = seg[(seg.posterior < 0.9) &
              (seg.low_complexity_frac > 0.8)]
suspect[["chrom", "start_morgan", "end_morgan", "hap", "anc"]]

3. Confirm reciprocal structure. The suspect tracts are not random low-quality calls. They
form reciprocal pairs: each pair appears at the same chromosome and coordinates on both haplo-
types, but with opposite ancestry labels.




Figure 3. Reciprocal artifact structure. Each thick mark is a suspect micro-tract that passed the
Figure 2 low-posterior/high-complexity screen. The x-axis is genome-wide Morgan position, and the y-axis
separates the two transmitted haplotypes h1 and h2. Colors are arbitrary visual separators for the four
matched coordinate pairs; they do not encode ancestry labels. At each colored coordinate pair, the h1 and


                                                     8

## Page 9

h2 micro-tracts have the same genomic interval but opposite A/B ancestry labels, which is the reciprocal
pattern consistent with phase-related local-ancestry error rather than true transmitted ancestry changes.
4. Repair the tract path after filtering. The reference cleanup removes the reciprocal suspect
tracts and then merges adjacent same-ancestry segments separated by gaps ≤ 0.05 Morgan. This is
the simplest way to represent the intended cleaned tract path. Under the report’s switch definition,
however, the answer depends on adjacent different-ancestry transitions, not on the physical row
count after a same-ancestry micro-tract is removed. Therefore a chr3-corrected implementation
that drops the reciprocal suspects but does not merge same-ancestry flanks gives approximately
p = 0.2764/0.7217 and t = 3.0172/6.0096, which remains inside the released answer tolerances.
The important answer-affecting decision is to remove the reciprocal low-confidence artifacts and
then count only genuine adjacent different-ancestry switches.




Figure 4. Switch-count impact of repair. Bars show within-chromosome ancestry-switch count J after
sorting outputs into parent1 (lower-A parent) and parent2 (higher-A parent). Blue bars use the raw tract
table; orange bars use the cleaned table after removing reciprocal micro-tracts and merging same-ancestry
flanks separated by small gaps. The drop from blue to orange is the switch-count inflation caused by treating
the micro-tract artifacts as real ancestry changes.
5. Correct chr3 labels. After artifact repair, compute per-chromosome ancestry-A fractions
for each haplotype. Chr1, chr2, and chr4 agree on the same ordering: h1 is the high-A haplotype
and h2 is the low-A haplotype, with h1–h2 A-fraction differences of approximately +0.242, +0.465,
and +0.401. Chr3 reverses that ordering with a difference of approximately −0.669. That cross-
chromosome inconsistency is the evidence for label harmonization: the A/B labels on chr3 are
inverted relative to the other chromosomes, and swapping them restores a positive chr3 difference
of approximately +0.669. Without this step, the cleaned genome-wide fractions remain in the
wrong basin: p ≈ 0.4794/0.5674 rather than 0.2734/0.7248.

by_chr = repaired.groupby(["chrom", "hap"]).A_fraction()
delta = by_chr["h1"] - by_chr["h2"]
print(delta)   # chr3 has the opposite sign from chr1/chr2/chr4




                                                     9

## Page 10

Figure 5. Per-chromosome A fractions before and after label correction. Blue bars are haplotype
h1 and orange bars are haplotype h2. The dotted horizontal reference line marks A ancestry fraction 0.5 in
both panels. The left panel is after artifact QC but before chr3 label correction; the arrow marks chr3, the
only chromosome where h1 has less A ancestry than h2. The right panel swaps A and B labels on chr3, after
which all four chromosomes agree that h1 is the higher-A haplotype and h2 is the lower-A haplotype.
6. Compute parent-specific called-span fractions. After artifact repair and chr3 label cor-
rection, compute A-tract length divided by total called tract length separately for each haplotype.
The called-span convention matters because the prompt asks for the fraction across the called tract
span, not across the full map length. The result is:

                                    ph2 = 0.2734,        ph1 = 0.7248.

Pooling across haplotypes gives p ≈ 0.4988 even after cleaning. That pooled value is scientifically
meaningful only for the individual’s aggregate ancestry; it destroys the parent-specific signal that
this case study asks the analyst to recover. Parent-asymmetric admixture and recent-ancestor
ancestry summaries are exactly the setting where parent-specific estimation is needed [1,6]. Figure
5 shows the same parent-specific separation after label correction.
Hard-call and posterior-weighted fractions. The reference analysis treats each retained,
repaired tract as a hard local-ancestry call when computing ph . A closely related posterior-weighted
variant is also defensible: after the same artifact screen, flank merge, chr3 label correction, parent
sorting, and map-denominator choice, retained tracts can contribute posterior-weighted ancestry
lengths while the switch count Jh remains path-based on the cleaned hard-call tract sequence. That
variant gives parent1 A fraction= 0.2802, parent1 t= 2.9921, parent2 A fraction= 0.7181,
and parent2 t= 5.9613, which is inside the released answer tolerances. This tolerance does not
accept posterior use as a substitute for the earlier decisions: without chr3 label correction, posterior-
only filtering remains in the wrong ancestry-fraction basin around 0.48/0.57.
7. Use the map file for total chromosome length. The cleaned tracts still do not tile
the chromosomes. Summing cleaned tract lengths gives L ≈ 10.95 Morgan, and summing per-
chromosome endpoint spans gives L ≈ 11.15 Morgan. Both are smaller than the declared map total,
L = 11.6 Morgan, because the released local-ancestry calls contain gaps and telomeric truncation.
The switch-count estimator is defined over the full genetic map length on which recombination
could have generated ancestry switches, so the correct denominator is the map file, not the called
span. Using tract length gives t = 3.2075/6.4076; using endpoint span gives t = 3.1604/6.2948.


                                                    10

## Page 11

L = map_info.length_morgan.sum()      # 11.6
t_h = J_h / (2 * L * p_h * (1 - p_h))




Figure 6. Boundary and denominator diagnostics. In the left panel, blue bars count only
within-chromosome ancestry switches J, while orange bars incorrectly concatenate chromosomes and count
chromosome-boundary jumps as switches. In the right panel, blue bars use the correct map denominator
L = 11.6 Morgans from map info.tsv.gz, orange bars use the shorter called-tract length, and green bars
use the endpoint-span length. Parent1 is the lower-A parent and parent2 is the higher-A parent. The y-axis
is switch count J on the left and estimated generations t on the right.
8. Assemble the requested answer. The final numerical accounting is:
                                                 14
                            th2 =                                  = 3.0378,
                                  2 · 11.6 · 0.2734 · (1 − 0.2734)
                                                 28
                            th1 =                                  = 6.0506.
                                  2 · 11.6 · 0.7248 · (1 − 0.7248)

The prompt defines parent1 as the haplotype with the smaller ancestry-A fraction. Therefore h2
maps to parent1 and h1 maps to parent2.




                                                   11

## Page 12

Figure 7. Final switch-count model fit. The x-axis is called-span ancestry-A fraction p, and the y-axis
is expected within-chromosome switch count under the single-pulse model E[J] = 2Ltp(1 − p). Blue denotes
parent1 (the lower-A parent) and orange denotes parent2 (the higher-A parent). Curves show the expected
switch count as p varies while holding the fitted t in the legend fixed; circular markers show the observed
cleaned summaries (p, J) used for the final answer. The fit uses the full map length L = 11.6 Morgans.


8    Estimand
The estimands are the parent-specific ancestry-A fractions and single-pulse admixture times. The
ancestry fraction is deliberately defined on the called tract span because that is the quantity
requested in the prompt. The time estimator uses the full map length because the Poisson switch
process is defined over the chromosome map, including uncalled intervals:
                                  P      (h)
                                      i ℓi · 1[anci = A]                  Jh
                           ph =             P (h)        ,   th =                                      (8)
                                                                    2L ph (1 − ph )
                                             i ℓi

        (h)
where ℓi are cleaned
                  P      called tract lengths for haplotype h, Jh is the within-chromosome switch
count, and L = c Lc is the chromosome total from map info.tsv.gz. The naive approach is
biased because uncleaned data inflates Jh , the chr3 inversion biases ph , and using called-tract
totals in place of L inflates th . The time parameter th is the generation-time parameter of the
single-pulse ancestry-switch process, not a row index or calendar date. The switch count Jh counts
different-ancestry flanks across small repaired gaps within a chromosome after removing reciprocal
artifacts, while chromosome boundaries are never counted as recombination switches.


9    Estimator
The correct estimator proceeds in four steps:
Step 1 (quality control and repair): Identify suspect tracts with posterior < 0.9 and low-
complexity > 0.8. Check for reciprocal pairs (same chromosome, same coordinates, different hap-
lotype, opposite ancestry). Remove all suspect tracts in reciprocal pairs. Merge flanking segments
that share the same ancestry and are separated by a gap ≤ 0.05 Morgan.
Step 2 (Label correction): Examine per-chromosome ancestry-A fractions for each haplotype.
Detect that chr3 has an inverted pattern (h1 is low-A on chr3 but high-A on chr1/chr2/chr4). Swap
A ↔ B labels on chr3.
Step 3 (Summary statistics): For each haplotype h, compute:
                                P    (h)
                                  i ℓi · 1[anci = A]
                         ph =           P (h)                                                          (9)
                                          i ℓi
                                n                                         o
                                         (h)     (h)
                         Jh =    i : anci ̸= anci−1 and chromi = chromi−1                             (10)

Step 4 (Single-pulse estimator): Under a single recent admixture pulse, the expected number
of within-chromosome switches follows a Poisson process with rate 2tp(1 − p) per Morgan [1,2].
Here t is the pulse-generation parameter, ph is the called-span ancestry fraction, Jh counts repaired



                                                      12

## Page 13

within-chromosome ancestry switches across adjacent called segments, and L is the full map length
supplied by map info.tsv.gz:
                        X                                                 Jh
                   L=        Lc from map info.tsv.gz,       t̂h =                           (11)
                         c
                                                                    2 L ph (1 − ph )

Sort results by ph ascending: parent1 is the haplotype with smaller ph .




                                                13

## Page 14

10      Decision-Point and Ablation Walkthrough
     The table below combines the ablation and sensitivity results with the stage at which each shortcut fails. The ancestry-fraction fields use
     absolute windows of 0.01, while the two timing fields use absolute windows of 0.05 and 0.10; the posterior-weighted ancestry sensitivity
     and chr3-corrected no-merge cleanup sensitivity remain inside those windows and are therefore target-equivalent for the released report.
     For compactness in the quantitative-output column, p1, t1, p2, and t2 abbreviate the released fields parent1 A fraction, parent1 t,
     parent2 A fraction, and parent2 t, respectively.

     Decision point           Analysis / ablation              Quantitative output                       Pass?   Failure point    Why the approach is wrong
     Reference pipeline       Reference analysis               p1 0.2734, t1 3.0378, p2 0.7248, t2 6.0506 yes    none             Reference artifact repair, chr3
                                                                                                                                  label correction, parent sorting,
                                                                                                                                  and full-map denominator.
     Acceptable sensitivity   Posterior-weighted ancestry      0.2802, 2.9921, 0.7181, 5.9613            yes     none             Posterior-weighted ancestry
                              sensitivity                                                                                         fractions remain within the public
                                                                                                                                  tolerance windows.
     Acceptable sensitivity   Drop suspects without merging    0.2764, 3.0172, 0.7217, 6.0096            yes     none             Counts only adjacent
                              flanks, with chr3 correction                                                                        different-ancestry switches, so
                                                                                                                                  physical same-ancestry flank
                                                                                                                                  merging is not answer-affecting
                                                                                                                                  under released tolerances.
14   Artifact QC              No artifact QC                   0.4849, 3.7966, 0.5619, 6.3035            no      Stage 1          Counts reciprocal low-confidence
                                                                                                                                  micro-tracts as real ancestry
                                                                                                                                  switches.
     Boundary handling        Count chromosome-boundary        0.2734, 3.6888, 0.7248, 6.6989            no      Stage 3          Treats chromosome boundaries as
                              transitions                                                                                         recombination switches.
     Compound omission        No QC and boundary transitions   0.4849, 4.3143, 0.5619, 6.8288            no      Stages 1 and 3   Combines micro-tract artifacts
                              counted                                                                                             with chromosome-boundary switch
                                                                                                                                  inflation.
     Length shortcut          Length filter at 0.10 Morgan     0.4814, 2.5898, 0.5722, 4.4022            no      Stage 1          Uses length filtering as a
                                                                                                                                  substitute for reciprocal-artifact
                                                                                                                                  identification and repair.
     Length shortcut          Length filter at 0.20 Morgan     0.5039, 2.0691, 0.5750, 2.8222            no      Stage 1          Drops real tracts along with
                                                                                                                                  artifacts and distorts timing.
     Length shortcut          Length filter at 0.40 Morgan     0.4970, 1.3794, 0.5890, 0.8903            no      Stage 1          Over-filters the local-ancestry
                                                                                                                                  mosaic.
     Output convention        Unsorted h1/h2 output labels     0.7248, 6.0506, 0.2734, 3.0378            no      Stage 3          Reports arbitrary haplotype labels
                                                                                                                                  instead of sorting parent1 by lower
                                                                                                                                  A fraction.
     Parent-specificity       Pool haplotypes before QC        0.5233, 5.0109, 0.5233, 5.0109            no      Stage 3          Averages away the parent-specific
                                                                                                                                  admixture histories.
     Parent-specificity       Pool haplotypes after cleaning   0.4988, 3.6207, 0.4988, 3.6207            no      Stage 3          Still collapses the lower-A and
                                                                                                                                  higher-A haplotypes into one
                                                                                                                                  estimand.

## Page 15

Decision point        Analysis / ablation                Quantitative output              Pass?   Failure point        Why the approach is wrong
     Label harmonization   Posterior-only filtering without   0.4820, 3.1075, 0.5653, 5.6131   no      Stage 2              Removes the same low-posterior
                           chr3 correction                                                                                  suspects but leaves the
                                                                                                                            chromosome-3 A/B ancestry labels
                                                                                                                            inverted.
     Label harmonization   Low-complexity-only filtering      0.4820, 3.1075, 0.5653, 5.6131   no      Stage 2              Removes the same low-complexity
                           without chr3 correction                                                                          suspects but leaves the
                                                                                                                            chromosome-3 A/B ancestry labels
                                                                                                                            inverted.
     Label harmonization   No chr3 label correction           0.4794, 2.4179, 0.5674, 4.9168   no      Stage 2              Leaves the chromosome-3 A/B
                                                                                                                            ancestry labels inverted relative to
                                                                                                                            other chromosomes.
     Map denominator       Use cleaned tract length for L     0.2734, 3.2075, 0.7248, 6.4076   no      Stage 4              Uses called span rather than the
                                                                                                                            full recombination-map length.
     Map denominator       Use endpoint span for L            0.2734, 3.1604, 0.7248, 6.2948   no      Stage 4              Uses observed endpoint span and
                                                                                                                            misses uncalled/telomeric map
                                                                                                                            length.
     Compound omission     No label correction and no map     0.4794, 2.5529, 0.5674, 5.2069   no      Stages 2 and 4       Combines chr3 label inversion with
                           denominator                                                                                      the wrong timing denominator.

                           Table 2: Unified decision-point and ablation walkthrough for parent-specific recent-pulse ancestry timing.

15

## Page 16

11   References
 1. Avadhanam S, Williams AL. Simultaneous inference of parental admixture proportions and
    admixture times from unphased local ancestry calls. American Journal of Human Genetics
    109(8):1405–1420 (2022). doi: 10.1016/j.ajhg.2022.06.016; PMCID: PMC9388397.

 2. Gravel S. Population genetics models of local ancestry. Genetics 191(2):607–619 (2012). doi:
    10.1534/genetics.112.139808.

 3. Maples BK, Gravel S, Kenny EE, Bustamante CD. RFMix: a discriminative modeling ap-
    proach for rapid and robust local-ancestry inference. American Journal of Human Genetics
    93(2):278–288 (2013). doi: 10.1016/j.ajhg.2013.06.020; PMCID: PMC3738819.

 4. Avadhanam S, Williams AL. Phase-free local ancestry inference mitigates the impact of switch
    errors on phase-based methods. G3: Genes, Genomes, Genetics 15(8):jkaf122 (2025). doi:
    10.1093/g3journal/jkaf122; PMCID: PMC12341942.

 5. Wei Y, Zhi D, Zhang S. Recomb-Mix: fast and accurate local ancestry inference. Bioin-
    formatics 41(Supplement 1):i180–i188 (2025). doi: 10.1093/bioinformatics/btaf227; PMCID:
    PMC12261469.

 6. Zhang Y, Zhang H, Wu Y. A general approach for inferring the ancestry of recent ancestors of
    an admixed individual. Proceedings of the National Academy of Sciences 121(2):e2316242120
    (2024). doi: 10.1073/pnas.2316242120.




                                             16
