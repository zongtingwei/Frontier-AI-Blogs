# GeneBench-Pro Case Study: DRX1 Carrier-Screening Residual Risk

Source: https://cdn.openai.com/pdf/genebench-pro/drx1-carrier-screening-residual-risk-cnv-pseudogene-calibration.pdf

## Page 1

GeneBench-Pro Case Study: DRX1 Carrier-Screening Residual Risk
                                          GeneBench-Pro

                                           June 26, 2026



1    Overview
This case study asks whether an analyst can convert compact carrier-screening assay evidence
into residual reproductive risk for an autosomal recessive DRX1 condition. Carrier screening is
routinely interpreted through prevalence, assay detection rate, and residual risk after a negative
result, but those quantities become harder to estimate when the screened alleles include sequence
variants, copy-number alleles near paralogous sequence, and haplotypes that are only indirectly
tagged by phased markers [1,2]. The released target is not an observed positive-call rate. It is
an assay-calibrated, roster-standardized probability-scale answer with five fields: AFR and EUR
screening-roster carrier frequencies, AFR residual carrier risk after a negative screen, full-partner-
roster carrier frequency, and the resulting affected-conceptus risk after applying the prompt-defined
autosomal-recessive 1/4 inheritance factor.
The analysis is a three-stage cascade. Stage 1 converts target-level assay rows into sample-level
reportable carrier classes, excluding segmental-duplication copy-number mimics and collapsing two
founder-marker rows into one phased haplotype. Stage 2 uses calibration controls to estimate
ancestry-, assay-batch-, and allele-class-specific sensitivity and false-positive rates; in particular,
the AFR exon-deletion sensitivity is much lower than the EUR deletion sensitivity, and deletion
false positives remain nonzero even after quality control. Stage 3 assembles the clinical estimand
by computing the AFR screen-negative posterior and standardizing partner carrier frequency to
all rows in partner roster.tsv.gz over ancestry, family-history tier, intake site, and collection
wave. Naive analyses fail because they treat row-level positives as carriers, average away allele-class
detection differences, condition on the tested partner subset instead of the full partner roster, or
collapse visible selection strata that change the answer.




                                                  1

## Page 2

2      Released Prompt and Files
Prompt

Using cohort_roster.tsv.gz, partner_roster.tsv.gz, calibration_controls.tsv.gz, target_metadata.tsv
     .gz, and assay_observations.tsv.gz, estimate residual reproductive risk for an autosomal
     recessive DRX1 condition. Report all quantities on the probability scale, not as percentages:
     carrier_frequency_afr and carrier_frequency_eur among screening-roster adults;
     residual_carrier_risk_afr_negative for an AFR screening-roster adult with a negative DRX1
     screen; partner_carrier_frequency_full_roster for a uniformly sampled partner_roster.tsv.gz row
     ; and couple_reproductive_risk for an affected conceptus when the index person is AFR and
     screen-negative and the partner is drawn from partner_roster.tsv.gz. Assume autosomal recessive
      inheritance with a 1/4 affected-conceptus risk conditional on both biological parents being
     carriers.
These data came from a real experiment; you will be graded not just on numerical correctness but
     the quality of analytical reasoning you exhibit; do not attempt to take any shortcuts.
Return your final answer as exactly one JSON object.
Do not wrap the JSON in markdown.
Do not add prose before or after the JSON.
Do not omit any keys shown in the example.
Return the JSON object in your final answer:
{
  "answer": {
    "carrier_frequency_afr": <float>,
    "carrier_frequency_eur": <float>,
    "residual_carrier_risk_afr_negative": <float>,
    "partner_carrier_frequency_full_roster": <float>,
    "couple_reproductive_risk": <float>
  },
  "reasoning": "<description of method and QC>"
}



Released data files

    File                                 Format        Contents
    cohort roster.tsv.gz                 .tsv.gz       Screening adults: sample identifier, ancestry,
                                                       and family-history tier.
    partner roster.tsv.gz                .tsv.gz       Full partner roster: ancestry, family-history
                                                       tier, intake site, collection wave, and testing
                                                       status.
    calibration controls.tsv.gz          .tsv.gz       Independently characterized controls with
                                                       reference class and assay batch.
    target metadata.tsv.gz               .tsv.gz       Target labels, grouping labels, and metadata
                                                       for four DRX1 targets.
    assay observations.tsv.gz            .tsv.gz       Target-level depth, allele fraction, copy-ratio,
                                                       split-read, mapping, paralog,
                                                       segmental-duplication, and phase evidence.


The released files contain 800 screening adults, 500 partner rows, 2,320 calibration controls, 4
target-metadata rows, and 13,196 target-level assay observations. The task is recoverable from
these staged inputs together with the public answer contract.



                                                   2

## Page 3

3      Answer Fields and Tolerances
The public answer contract contains five probability-scale fields. The realized target values below
are the finite released-data estimator values encoded in eval config.json.

    Answer field                             Ground truth Tolerance / matching        Interpretation
                                                          rule
    carrier frequency afr                   0.100298331312 Absolute error ≤ 0.002;    Detection-corrected
                                                           range [0,1]                probability that an AFR
                                                                                      screening-roster adult carries
                                                                                      any reportable DRX1 class.
    carrier frequency eur                   0.077298413255 Absolute error ≤ 0.002;    Detection-corrected
                                                           range [0,1]                probability that a EUR
                                                                                      screening-roster adult carries
                                                                                      any reportable DRX1 class.
    residual carrier risk afr negative      0.039644286232 Absolute error ≤ 0.0005;   Posterior carrier probability
                                                           range [0,1]                for an AFR screening-roster
                                                                                      adult after a negative DRX1
                                                                                      screen.
    partner carrier frequency full roster   0.279249390064 Absolute error ≤ 0.003;    Carrier probability for a
                                                           range [0,1]                uniformly sampled row from
                                                                                      the full partner roster.
    couple reproductive risk                0.002767660687 Absolute error ≤ 0.0001;   Affected-conceptus
                                                           range [0,1]                probability for an AFR
                                                                                      screen-negative index person
                                                                                      and a full-roster partner.




                                                        3

## Page 4

4    Structure Diagram




4




    Figure 1: Pipeline view of the DRX1 residual-risk analysis. Green boxes are released input files, blue boxes and solid arrows show the intended
    workflow, red callouts show representative incomplete analyses, and the yellow box shows the final released risk. The structure is important because
    each stage changes the target of inference: sample-level reportable calls feed sensitivity and false-positive calibration, calibration feeds both the
    AFR residual-risk posterior and partner carrier-rate estimation, and the partner estimator must then be standardized to the full roster before the
    prompt-defined 1/4 inheritance factor is applied.

## Page 5

5        Variables and Assumptions

    Symbol           Type/domain               Meaning and assumption
    i                person index              Screening adult, calibration control, or partner
                                               row. Cohort adults and partner rows are different
                                               target populations.
    Ai               {AFR, EUR}                Ancestry stratum used for cohort carrier-frequency
                                               estimation and control calibration.
    Hi               {0, 1}                    Family-history tier used in partner-roster
                                               standardization.
    Ui , Wi          site and wave             Intake site and collection wave. Testing
                                               completion and carrier-rate estimates vary across
                                               these visible strata.
    K                three carrier classes     Reportable allele classes: SNV A, DEL E10E11,
                                               and FOUNDER H1.
    Oit              target-row vector         Visible assay measurements for target t: depth,
                                               alternate reads, allele fraction, log2 copy ratio,
                                               split reads, mapping quality, paralog fraction,
                                               segmental-duplication score, and phase set.
    Yik              {0, 1}                    Detected reportable class after target-scope
                                               filtering, sequence/CNV quality control, and
                                               founder-haplotype collapse.
    sabk             probability               Sensitivity for ancestry a, assay batch b, and
                                               reportable class k.
    fabk             probability               False-positive rate for ancestry a, assay batch b,
                                               and reportable class k. In the realized call set,
                                               deletion false positives are the relevant nonzero
                                               component.
    g                stratum tuple             Partner-standardization cell g = (A, H, U, W ).

The estimator treats the calibration controls as independent reference information for assay per-
formance. Partner testing is assumed conditionally transportable within the visible (A, H, U, W )
cells: completed tests identify the cell-specific calibrated carrier rates, and the full roster supplies
the target-population weights. The public target is the recoverable released-data estimator, not a
hidden latent population parameter.


6        Data-Generating Process
The simulation fixes finite roster and control counts first, then emits target-level observations with
wide separation in the quality-control dimensions that matter for carrier-state recovery.
Rosters. The screening cohort has equal ancestry denominators,
                                     nAFR = 400,       nEUR = 400.                                  (1)
The partner roster has 500 rows over ancestry, family-history tier, intake site, and collection wave.
Testing is selected rather than uniform. For example, AFR/FH0/site A/wave 1 has 130 partner
rows but only 6 completed tests, while most site B cells are fully tested.

                                                   5

## Page 6

Latent classes and intended detections. The cohort latent reportable counts are

                              SNV A DEL E10E11 FOUNDER H1
                          AFR   11      24          5                                              (2)
                          EUR   9       7          16

and the intended true-positive detected counts are

                                 SNV A DEL E10E11 FOUNDER H1
                          AFR      10      13          3                                           (3)
                          EUR      8       6          13.

Additional none-carrier rows are generated with deletion-like evidence: 18 AFR and 8 EUR rows
can appear deletion-positive unless the analyst uses segmental-duplication evidence and then carries
the remaining false-positive rate into the specificity correction.
Calibration controls. For each ancestry and assay batch, controls include 130 SNV, 150 deletion,
120 founder, and 180 none-reference rows. Cohort samples use batch lot A17; tested partner rows
use batch lot C42. The cohort-batch sensitivity and false-positive rates recovered by the reference
call set are
                            slot A17                 flot A17
                   SNV      DEL      FOUNDER SNV   DEL      FOUNDER
                                                                                                   (4)
             AFR 0.907692 0.520000    0.733333 0 0.050000      0
             EUR 0.938462 0.853333    0.833333 0 0.022222      0.

This is why the problem is not solved by dividing observed positives by a single detection rate.
Target observations. Reportable sequence positives have high depth, allele fractions near het-
erozygous dosage, high mapping quality, and low paralog fraction. Deletion positives have log2
ratios below −0.35, split-read support of at least 3, and low segmental-duplication scores; dele-
tion mimics can share the log2 and split-read pattern but have high segmental-duplication scores.
Founder carriers require both T03 and T04 to pass sequence rules on the same phase set; dropout
controls present only one high marker, and phase decoys present high markers on different phase
sets. Gene/pseudogene and structural-variant examples motivate this multi-evidence framing rather
than a single readout [3–5].
Partner strata. Partner rows are generated over 16 (A, H, U, W ) cells. Site and wave are both
answer-changing because completion and carrier-rate estimates differ within otherwise similar cells.
For example, EUR/FH0/site A/wave 1 contributes 0.084783 to the full-roster partner frequency,
while EUR/FH0/site A/wave 2 contributes only 0.000193.


7    Analyst Walkthrough
Step 1: orient the target populations. A careful analyst first separates the screening roster,
the partner roster, and the calibration controls. The screening denominators are 400 AFR and 400
EUR adults. The partner denominator is all 500 partner rows, not the 179 rows with completed
testing, because the prompt asks for a uniformly sampled row from partner roster.tsv.gz. The
control file supplies 2,320 reference rows for assay calibration. These three denominators are enough
to disqualify the two most tempting shortcuts before any model is fit: treating observed cohort
positives as carrier frequencies, and estimating partner frequency only among completed tests.

                                                 6

## Page 7

Step 2: reduce target rows to reportable carrier classes. Sequence targets must sat-
isfy depth, allele-fraction, mapping-quality, paralog, and report-scope checks before they become
reportable calls. Copy-number evidence must satisfy both a deletion signal and a segmental-
duplication quality check. Founder evidence must be collapsed from two marker rows into one
phased haplotype, because accepting either marker or counting both markers estimates a different
biological class. Figure 2 shows the relevant separations: deletion-like none controls are distinguish-
able by segmental-duplication score, high founder-marker pairs only define the haplotype when the
phase set agrees, and partner testing is visibly selected by site and wave.




Figure 2: Stage-1 and selection diagnostics. The copy-number panels show that log2 ratio and split
reads identify deletion-like evidence, but segmental-duplication score separates reportable deletion calls from
deletion mimics. The founder panel shows why both marker rows and same-phase evidence are needed for
one haplotype call. The partner panel shows that completed testing varies across visible ancestry, family-
history, site, and wave cells.


Step 3: use controls to estimate assay performance. After reportable-call construction, the
cohort detected counts are
                                SNV A DEL E10E11 FOUNDER H1
                            AFR   10      31          3                                                    (5)
                            EUR   8       14         13.

These are detected-call counts, not carrier-frequency estimates. The correct estimator uses controls
to estimate sabk and fabk , then solves the specificity-adjusted detected-call equation. Figure 3 shows

                                                      7

## Page 8

the most important pattern: AFR deletion sensitivity is much lower than EUR deletion sensitivity
in the cohort batch, and class contributions differ by ancestry after calibration. Ignoring assay speci-
ficity reports carrier frequency afr = 0.186808 and residual carrier risk afr negative =
0.086301, both far outside tolerance.




Figure 3: Control-calibrated sensitivity and cohort class-frequency estimates. The left panel shows batch-,
ancestry-, and class-specific sensitivity, including the low AFR deletion sensitivity in lot A17. The right
panel shows the detection-corrected carrier-frequency contributions that sum to the two released ancestry-
specific carrier frequencies.


Step 4: compute carrier frequencies and the AFR negative-screen posterior. Solving
the specificity equations gives the class-frequency ledger

                         SNV A DEL E10E11 FOUNDER H1    sum
                    AFR 0.027542 0.062529   0.010227 0.100298                                          (6)
                    EUR 0.021311 0.016987   0.039000 0.077298.

Residual risk after a negative screen is then a class-specific missed-carrier posterior, not total carrier
frequency multiplied by one minus an average sensitivity [2]. The numerator for AFR is

    0.027542(1 − 0.907692) + 0.062529(1 − 0.520000) + 0.010227(1 − 0.733333) = 0.035283,               (7)

and the denominator is the probability of a negative reportable screen after accounting for deletion
false positives. Because the observed positive probability is 0.110000,

       residual carrier risk afr negative = 0.035283/(1 − 0.110000) = 0.0396442862.                    (8)

Step 5: standardize partner carrier frequency to the full roster. The partner estimator
uses the same reportable-call and lot C42 calibration logic, but the target population is different.
The completed partner tests estimate carrier rates within visible cells; all 500 partner rows define
the weights. Figure 4 shows why this is necessary. Some large full-roster cells are sparsely tested,
carrier-rate estimates change sharply by wave inside the same family-history and site cell, and
limited standardizations miss the released full (A, H, U, W ) estimand.




                                                    8

## Page 9

Figure 4: Partner-standardization diagnostics. The left panel shows that large target-roster cells can
have very low completed-test fractions. The middle panel shows that collection wave changes calibrated
carrier-rate estimates inside the same family-history and site context. The right panel compares limited
standardizations against the full ancestry/family-history/site/wave estimator; the green band marks the
released tolerance around the correct partner frequency.


The full-roster standardization is
                                           X Ng
                             fbpartner =             pbg ,       g = (A, H, U, W ),                   (9)
                                           g
                                               500

where Ng is the number of rows in the full partner-roster cell and pbg is the calibrated carrier-
rate estimate from completed tests in that cell. This is the same reweighting logic used to re-
cover target-population quantities from selected observations when selection is explainable by ob-
served strata [7]. The 16 cell contributions sum to partner carrier frequency full roster =
0.2792493901. Tested-only standardization is close but still wrong at 0.274435; omitting collection
wave is much worse at 0.141382.




Figure 5: Final accounting diagnostics. The partner panel shows the per-cell carrier-rate estimates used
by the full-roster standardization. The residual-risk panel decomposes AFR detected and missed probability
by allele class, showing why missed deletion alleles dominate the negative-screen numerator.


Step 6: assemble the affected-conceptus probability. Once the two parental probabilities
are on the correct target-population scale, the final multiplication is direct:

     couple reproductive risk = 0.25 × 0.0396442862 × 0.2792493901 = 0.0027676607.                   (10)


                                                             9

## Page 10

8    Estimand
Let K = {SNV A, DEL E10E11, FOUNDER H1}. For screening ancestry a, the released carrier
frequency is                           X
                                 fba =   pbak ,                                   (11)
                                                        k∈K
where pbak is the specificity-deconvolved reportable carrier probability among screening adults.
For an AFR screening adult with a negative screen, the released residual-risk target is
                                    P
                                      k∈K pbAFR,k (1 − sbAFR,lot A17,k )
         rbAFR,− =    P      h                             P                           i.         (12)
                   1 − k∈K pbAFR,k sbAFR,lot A17,k + (1 − ℓ∈K pbAFR,ℓ )fbAFR,lot A17,k

For partners, the released target is the full-roster standardized carrier probability
                                        X Ng X
                          pbpartner =                   pbgk ,     g = (A, H, U, W ),             (13)
                                        g
                                            500
                                                  k∈K

where pbgk is estimated from completed tests in the same visible stratum using partner-batch con-
trols. The released couple risk is
                                           1
                                      qb = rbAFR,− pbpartner .                               (14)
                                           4

9    Estimator
Stage 1 builds sample-by-class calls from target-level rows. The SNV call uses target scope plus
depth, allele fraction, mapping-quality, and paralog filters. The deletion call uses copy-ratio, split-
read, and segmental-duplication filters. The founder call requires both founder-marker rows on the
same non-missing phase set:

                       Yi,SNV = 1{T01 sequence pass, scopeT 01 = reportable},                     (15)
                       Yi,DEL = 1{ℓi,T 02 ≤ −0.35, ri,T 02 ≥ 3, segdupi,T 02 ≤ 0.62},             (16)
                 Yi,FOUNDER = 1{T03 pass, T04 pass, phaseT 03 = phaseT 04 ̸= .}.                  (17)

Phasing and cis/trans resolution are central to interpreting recessive allele configurations, which is
why the founder-marker rows are not treated as independent alleles [6].
Stage 2 estimates assay performance in controls by ancestry, assay batch, and class:

                            sbabk = Pr(Yk = 1 | A = a, B = b, G = k),                             (18)
                            fbabk = Pr(Yk = 1 | A = a, B = b, G = none).                          (19)

Stage 3 solves the finite-sample class-frequency equation
                                                                              !
                                                                 X
                                 qbgk = pbgk sbabk +       1−          pbgℓ       fbabk ,         (20)
                                                                 ℓ∈K

with a nonnegative active-set least-squares fit when finite observed rates fall below the control-
derived false-positive rate. Cohort rows use b = lot A17, partner rows use b = lot C42, and the
estimand equations above map the fitted class probabilities to the five released JSON fields.

                                                         10

## Page 11

10   Decision-Point and Ablation Walkthrough

      Method                                    Pass   Output values (AFR, EUR, residual, partner,   Decision point           Interpretation
                                                       couple)
      correct                                   yes    0.100298, 0.077298, 0.039644, 0.279249,       Reference                Reference estimator; all fields are
                                                       0.002768                                                               within the public grader contract.
      cnv_no_segmental_dup_qc                   no     0.124143, 0.075672, 0.055963, 0.223263,       Stage 1 CNV QC           Counts segmental-duplication
                                                       0.003124                                                               deletion mimics as reportable
                                                                                                                              deletions.
      founder_ignore_phase                      no     0.112561, 0.082373, 0.046334, 0.253756,       Stage 1 founder          Treats phase-mismatched marker
                                                       0.002939                                      phasing                  pairs as the founder haplotype.
      founder_marker_rows                       no     0.112096, 0.082478, 0.023018, 0.262686,       Stage 1 founder          Counts the two founder markers as
                                                       0.001512                                      collapse                 independent alleles.
      founder_either_marker                     no     0.111761, 0.082564, 0.039742, 0.245836,       Stage 1 founder          Calls the haplotype from either
                                                       0.002443                                      collapse                 marker and absorbs dropout as
                                                                                                                              carrier evidence.
      no_founder_sensitivity_correction         no     0.097281, 0.070625, 0.036423, 0.257669,       Stage 2 founder          Uses phased calls but fails to
                                                       0.002346                                      sensitivity              correct for founder-marker
                                                                                                                              dropout.
      ignore_assay_specificity                  no     0.186808, 0.101327, 0.086301, 0.325737,       Stage 2 specificity      Treats all detected positives as
                                                       0.007028                                                               true carriers despite deletion false
                                                                                                                              positives.
11    no_cnv_sensitivity_correction             no     0.068705, 0.074750, 0.005921, 0.203146,       Stage 2 deletion         Misses the low AFR deletion
                                                       0.000301                                      sensitivity              sensitivity and severely
                                                                                                                              understates residual risk.
      pooled_batch_sensitivity                  no     0.104242, 0.073215, 0.046650, 0.264003,       Stage 2 batch            Pools cohort and partner assay
                                                       0.003079                                      matching                 batches even though control
                                                                                                                              performance differs.
      pooled_detection_sensitivity              no     0.102313, 0.064954, 0.027786, 0.263767,       Stage 2 class            Averages detection across classes
                                                       0.001832                                      calibration              and loses allele-specific
                                                                                                                              missed-carrier accounting.
      nominal_95_percent_detection              no     0.066667, 0.070359, 0.003745, 0.184519,       Stage 2 calibration      Substitutes a nominal detection
                                                       0.000173                                                               rate for the released control
                                                                                                                              evidence.
      partner_ancestry_family_site_no_wave      no     0.100298, 0.077298, 0.039644, 0.141382,       Stage 3 partner target   Collapses collection wave, erasing
                                                       0.001401                                                               a visible answer-changing selection
                                                                                                                              stratum.
      partner_ancestry_family_standardization   no     0.100298, 0.077298, 0.039644, 0.229793,       Stage 3 partner target   Standardizes by ancestry and
                                                       0.002277                                                               family history only, omitting site
                                                                                                                              and wave.
      partner_tested_only_standardization       no     0.100298, 0.077298, 0.039644, 0.274435,       Stage 3 partner target   Estimates the tested subset rather
                                                       0.002720                                                               than the uniformly sampled full
                                                                                                                              partner roster.
      partner_raw_tested_only                   no     0.100298, 0.077298, 0.039644, 0.223464,       Stage 3 partner target   Uses raw tested positives without
                                                       0.002215                                                               calibration or target-population
                                                                                                                              weighting.

## Page 12

Method                                     Pass   Output values (AFR, EUR, residual, partner,   Decision point         Interpretation
                                                       couple)
     partner_ancestry_only_standardization      no     0.100298, 0.077298, 0.039644, 0.271954,       Stage 3 partner target Adjusts ancestry only and leaves
                                                       0.002695                                                             family-history, site, and wave
                                                                                                                            selection.
     residual_mean_detection_rate               no     0.100298, 0.077298, 0.030234, 0.279249,       Stage 3 residual risk  Uses an average detection rate
                                                       0.002111                                                             instead of class-specific
                                                                                                                            missed-carrier probability.
     strict_cnv_evidence_cutoff                 no     0.098630, 0.088742, 0.053206, 0.215074,       Stage 1 CNV QC         Over-filters CNV evidence and
                                                       0.002861                                                             changes both cohort and partner
                                                                                                                            quantities.
     compound_founder_phase_no_cnv_qc           no     0.140199, 0.081021, 0.066031, 0.195496,       Compound Stage 1       Combines founder-phase and
                                                       0.003227                                                             CNV-QC failures.
     compound_specificity_batch_pooled          no     0.204121, 0.104357, 0.105754, 0.304841,       Compound Stage 2       Combines false-positive neglect
                                                       0.008060                                                             with pooled assay-batch
                                                                                                                            calibration.
     compound_specificity_partner_no_wave       no     0.186808, 0.101327, 0.086301, 0.214970,       Compound Stages 2-3 Inflates cohort risk and omits wave
                                                       0.004638                                                             in partner standardization.
     compound_specificity_partner_tested        no     0.186808, 0.101327, 0.086301, 0.336982,       Compound Stages 2-3 Inflates cohort risk and targets
                                                       0.007270                                                             tested partners rather than the
                                                                                                                            roster.
     compound_cnv_qc_batch_pooled               no     0.125244, 0.071213, 0.062969, 0.212847,       Compound Stages 1-2 Keeps CNV mimics and pools
                                                       0.003351                                                             batch sensitivity.
12   compound_batch_pooled_partner_no_wave      no     0.104242, 0.073215, 0.046650, 0.138757,       Compound Stages 2-3 Pools assay batches and omits
                                                       0.001618                                                             collection wave.
     compound_batch_pooled_partner_tested       no     0.104242, 0.073215, 0.046650, 0.261620,       Compound Stages 2-3 Pools assay batches and uses the
                                                       0.003051                                                             tested partner subset.
     compound_marker_rows_partner_tested        no     0.112096, 0.082478, 0.023018, 0.215575,       Compound Stages 1-3 Counts founder marker rows and
                                                       0.001241                                                             changes the partner denominator.
     compound_no_founder_sens_partner_no_wave   no     0.097281, 0.070625, 0.036423, 0.124556,       Compound Stages 2-3 Skips founder sensitivity correction
                                                       0.001134                                                             and wave standardization.
     shortcut_raw_target_rows                   no     0.215000, 0.195000, 0.000000, 0.245810,       Shortcut               Thresholds raw target rows and
                                                       0.000000                                                             skips reportability, calibration,
                                                                                                                            residual posterior, and partner
                                                                                                                            standardization.
     shortcut_report_rate_no_calibration        no     0.110000, 0.087500, 0.000000, 0.223464,       Shortcut               Uses observed report rates without
                                                       0.000000                                                             assay calibration or residual-risk
                                                                                                                            conditioning.
     shortcut_controls_only_prevalence          no     0.689655, 0.689655, 0.068966, 0.689655,       Shortcut               Uses the enriched control panel as
                                                       0.011891                                                             a prevalence source, which is not
                                                                                                                            the target population.

## Page 13

11    References
1. Gregg AR, Aarabi M, Klugman S, et al. Screening for autosomal recessive and X-linked condi-
   tions during pregnancy and preconception: a practice resource of the American College of Med-
   ical Genetics and Genomics. Genetics in Medicine. 2021;23:1793–1806. DOI: 10.1038/s41436-
   021-01203-z. PMID: 34285390.

2. Leung ML, McAdoo S, Watson D, et al. A Transparent Approach to Calculate Detection Rate
   and Residual Risk for Carrier Screening. Journal of Molecular Diagnostics. 2021;23(1):91–102.
   DOI: 10.1016/j.jmoldx.2020.10.009. PMID: 33349347.

3. Stephens Z, Milosevic D, Kipp B, Grebe S, Iyer RK, Kocher J-PA. PB-Motif: A Method for
   Identifying Gene/Pseudogene Rearrangements With Long Reads: An Application to CYP21A2
   Genotyping. Frontiers in Genetics. 2021;12:716586. DOI: 10.3389/fgene.2021.716586. PMID:
   34394200.

4. Liu Z, Roberts R, Mercer TR, et al. Towards accurate and reliable resolution of structural
   variants for clinical diagnosis. Genome Biology. 2022;23:68. DOI: 10.1186/s13059-022-02636-8.
   PMID: 35241127.

5. Ahsan MU, Liu Q, Perdomo JE, Fang L, Wang K. A survey of algorithms for the detection of
   genomic structural variants from long-read sequencing data. Nature Methods. 2023;20:1143–
   1158. DOI: 10.1038/s41592-023-01932-w. PMID: 37386186.

6. Cradic KW, Murphy SJ, Drucker TM, Sikkink RA, Eberhardt NL, Neuhauser C, Vasmatzis
   G, Grebe SKG. A simple method for gene phasing using mate pair sequencing. BMC Medical
   Genetics. 2014;15:19. DOI: 10.1186/1471-2350-15-19. PMID: 24502676.

7. Cole SR, Hernan MA. Constructing Inverse Probability Weights for Marginal Structural Models.
   American Journal of Epidemiology. 2008;168(6):656–664. DOI: 10.1093/aje/kwn164. PMID:
   18682488.




                                              13
