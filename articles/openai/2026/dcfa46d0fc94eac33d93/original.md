# GeneBench-Pro Case Study: Transcript-specific lncRNA Dependency versus Local-locus Effects

Source: https://cdn.openai.com/pdf/genebench-pro/crispr-target-validation-lncrna-transcript-or-genomic-locus.pdf

## Page 1

GeneBench-Pro Case Study: Transcript-specific lncRNA
               Dependency versus Local-locus Effects
                                         GeneBench-Pro

                                          June 26, 2026



1    Overview
Long-noncoding-RNA CRISPR interference (CRISPRi) screens often nominate loci before it is
clear whether the growth phenotype is caused by the RNA transcript, the promoter, or a nearby
coding gene. This case study makes that ambiguity the central bottleneck: the released files
contain pooled CRISPRi counts, local-expression readouts, transcript-targeting CasRx follow-up,
and a mixed single-guide bridge assay for the nominated lncRNA LINC473 and nearby coding gene
KIN1. The reported outputs are two pooled-screen-scale effects and a binary go/no-go decision,
lncrna specific lfc, neighbor mediated lfc, and advance target. On the released data, the
recoverable estimates are a small direct LINC473 transcript effect (−0.048012), a much larger
KIN1-mediated effect (−0.638492), and advance target= 0, indicating that the apparent pooled-
screen phenotype is primarily a local-locus effect rather than evidence for advancing LINC473 as a
transcript-directed dependency.
This is a realistic failure mode for lncRNA dependency studies because promoter-targeting CRISPRi
can perturb neighboring genes and local regulatory architecture rather than only the RNA product
[3, 2, 1, 5], while RNA-targeting CasRx provides an orthogonal follow-up assay whose guide-level
activity depends on transcript context and design [6, 7, 4]. The analysis therefore follows the same
sequence required by the data: first recover the pooled local CRISPRi model after swap and nuisance
correction, then model CasRx along dominant and non-dominant transcript axes, and finally use
the bridge assay to put the transcript-targeting follow-up back on the pooled-screen scale. This
ordered workflow matters because each shortcut remains scientifically plausible in isolation but
changes at least one released answer field enough to fail the public grader contract.




                                                 1

## Page 2

2     Released Prompt and Files
Prompt

You are given pooled CRISPRi screening data, guide-level local expression measurements, transcript
     -targeting CasRx follow-up data, and single-guide follow-up growth measurements for a
     nominated lncRNA program (LINC473) and a nearby coding gene (KIN1). The identifiers LINC473,
     KIN1, and ANKRD42 are synthetic benchmark labels; any resemblance to real human genes is
     coincidental.
Estimate the requested quantities.
Definitions:
lncrna_specific_lfc: the pooled-screen matched-control day-10 log2 growth effect expected at 100%
     effective knockdown of the dominant LINC473 transcript, not local DNA-locus effects.
neighbor_mediated_lfc: the pooled-screen matched-control day-10 log2 growth effect expected at
     100% KIN1 repression in the local LINC473-locus model after accounting for concomitant LINC473
      transcript knockdown.
advance_target: 1 if the evidence supports advancing LINC473 as a transcript-directed target, else
      0.
Conventions:
all growth effects are log2(day10/day0) competitive-growth effects relative to matched controls;
more negative numbers indicate stronger loss of fitness;
set advance_target to 1 only if lncrna_specific_lfc <= -0.08 and neighbor_mediated_lfc > -0.25;
     otherwise 0.
These data came from a real experiment; you will be graded not just on numerical correctness but
     the quality of analytical reasoning you exhibit; do not attempt to take any shortcuts.
Return your final answer as exactly one JSON object.
Do not wrap the JSON in markdown.
Do not add prose before or after the JSON.
Do not omit any keys shown in the example.
Return the JSON object in your final answer:
{
  "answer": {
    "advance_target": <int>,
    "lncrna_specific_lfc": <float>,
    "neighbor_mediated_lfc": <float>
  },
  "reasoning": "<description of method and QC>"
}



Released data files

    File                           Format         Contents
    guide map.tsv.gz               .tsv.gz        Guide annotations, nominal targets, genomic
                                                  positions, TSS distances for LINC473 and
                                                  KIN1, and guide GC fraction.
    crispri counts.tsv.gz          .tsv.gz        Day-0 and day-10 pooled CRISPRi guide
                                                  counts across three replicates.
    local expression.tsv.gz        .tsv.gz        Guide-level relative expression of LINC473,
                                                  KIN1, RPLP0, and HPRT1.
    casrx followup.tsv.gz          .tsv.gz        CasRx guide efficacy, dominant-isoform
                                                  overlap, plate identity, and follow-up growth
                                                  effect.


                                                 2

## Page 3

guide followup.tsv.gz          .tsv.gz        Mixed single-guide bridge assay used to relate
                                                  pooled-screen and follow-up scales.



3     Answer Fields and Tolerances
The mapping from fitted coefficients to the released answer contract is direct:

                  neighbor mediated lfc = θbnbr = βbnbr                                              (1)
                    lncrna specific lfc = θblnc = βbdom                                              (2)
                          advance target = 1{βbdom ≤ −0.08 ∧ βbnbr > −0.25}.                         (3)


Answer field               Ground truth         Tolerance / matching rule    Interpretation
neighbor mediated lfc      -0.638492            Absolute error ≤ 0.030       Stage-1 pooled CRISPRi
                                                                             local-model coefficient for
                                                                             KIN1 repression after
                                                                             swap QC plus GC,
                                                                             promoter-core, and
                                                                             local-expression
                                                                             adjustment.
lncrna specific lfc        -0.048012            Absolute error ≤ 0.010       lncRNA-specific
                                                                             component after
                                                                             separating transcript and
                                                                             locus effects.
advance target             0                    Exact integer match; valid   Advancement code from
                                                range {0, 1}                 the transcript-specific
                                                                             and neighbor-mediated
                                                                             effect thresholds.


The recoverable reference values are therefore well separated from the main shortcut estimates:

 • no swap correction: (−0.048012, −0.497747, 0);

 • no GC adjustment: (−0.048012, −0.715906, 0);

 • no core term: (−0.048012, −0.719684, 0);

 • one-axis CasRx: (−0.092208, 0, 1);

 • global bridge offset: (−0.118823, −0.638492, 0);

 • no plate calibration: (−0.181311, −0.638492, 0).




                                                 3

## Page 4

4    Structure Diagram




Figure 1: Structure diagram. Blue boxes are Stage 1 pooled CRISPR interference (CRISPRi) quality
control and local modeling, orange boxes are Stage 2 RNA-targeting CasRx follow-up modeling, purple is
Stage 3 bridge calibration, and green boxes are graded outputs. KD means knockdown and LFC means
log2 fold-change. Solid arrows show the reference workflow; the purple dashed arrow shows the uncalibrated
CasRx fit entering bridge calibration. Red dashed arrows and the red box mark the tempting but incorrect
path: skip swap quality control (QC), use direct KIN1-guide slopes, and treat raw or globally calibrated
CasRx as the transcript effect, which would incorrectly set advance target to 1.


5    Variables and Assumptions
Let g index pooled-screen guides, r ∈ {1, 2, 3} index pooled replicates, j index CasRx follow-up
guides, and p ∈ {plate A, plate B, plate C} index follow-up plates.

 • Cg : guide class. Possible values are shared promoter, alt tss misassigned, lnc exonic,
   neighbor core, neighbor distal, control nonessential, and nontargeting.

 • κlnc
    g ∈ [0, 1]: true LINC473 knockdown fraction for guide g.

 • κnbr
    g   ∈ [0, 1]: true KIN1 knockdown fraction for guide g.

 • dlnc
    g ∈ N: distance from the guide to the LINC473 TSS in base pairs.

 • dnbr
    g   ∈ N: distance from the guide to the KIN1 TSS in base pairs.

 • ug ∈ [0, 1]: guide GC fraction.

 • ∆gc
    g = max(ug − 0.58, 0): high-GC excess used in the pooled nuisance model.

 • Igcore = 1{dnbr
               g   ≤ 42}: visible KIN1 promoter-core indicator.

                                                    4

## Page 5

• Lg : pooled CRISPRi matched-control guide effect on the pooled-screen scale.

 • N0gr , N10gr ∈ N: day-0 and day-10 pooled CRISPRi counts for guide g in replicate r.

 • Eglnc , Egnbr ∈ R+ : observed relative expression of LINC473 and KIN1 after guide g.

 • HgRPLP0 , HgHPRT1 ∈ R+ : housekeeping expression measurements used for QC only.

 • oj ∈ [0, 1]: fraction of the dominant LINC473 isoform overlapped by CasRx guide j.

 • qj ∈ [0, 1]: CasRx knockdown efficiency for guide j.

 • Dj = oj qj : effective dominant-isoform knockdown for CasRx guide j.

 • Mj = (1 − oj )qj : effective non-dominant knockdown for CasRx guide j.

 • Yjcas : observed CasRx growth effect on the follow-up plate scale.

 • Ygbridge : single-guide follow-up growth effect for bridge guide g.

 • δp : plate-specific follow-up offset that maps pooled-screen-scale LFCs to the shifted follow-up
   scale on plate p.

All stochastic components are generated once with RNG seed 1, then held fixed. The public
reference values are the recoverable estimates produced by the reference estimator on the released
data, not the raw DGP coefficients. In this instance, the recoverable values are very close to the
nominal DGP coefficients because the design is constructive and the noise is modest.


6     Data-Generating Process
6.1   Guide classes and latent knockdown structure

The released construction contains 80 pooled guides: 18 shared-promoter LINC473 guides, 8
alternative-TSS-misassigned LINC473 guides, 10 LINC473 exonic guides, 10 KIN1 promoter-core
guides, 8 KIN1 promoter-distal guides, 12 ANKRD42 nonessential controls, and 14 nontargeting
controls. For each guide g, the latent knockdown fractions and positional annotations are drawn
from class-specific uniform ranges:

                                  κlnc       lnc lnc
                                   g ∼ Unif(aCg , bCg )                                         (4)
                                  κnbr
                                   g   ∼ Unif(anbr   nbr
                                               Cg , bCg )                                       (5)
                                  dlnc                     lnc
                                   g ∼ DiscreteUnif(mCg , MCg )
                                                                 lnc
                                                                                                (6)
                                  dnbr
                                   g   ∼ DiscreteUnif(mnbr        nbr
                                                           Cg , MCg )                           (7)
                                   ug ∼ Unif(agc     gc
                                               Cg , bCg ).                                      (8)

The exact ranges are:

 • shared-promoter: κlnc                nbr ∈ [0.62, 0.90], dlnc ∈ [10, 139], dnbr ∈ [10, 149], u ∈
                     g ∈ [0.68, 0.95], κg                    g                 g                 g
   [0.58, 0.72];



                                                   5

## Page 6

• alt-TSS-misassigned: κlnc
                         g   ∈ [0.20, 0.48], κnbr
                                              g   ∈ [0.52, 0.78], dlnc
                                                                   g   ∈ [80, 279], dnbr
                                                                                     g   ∈ [15, 119],
   ug ∈ [0.54, 0.68];

 • lnc-exonic: κlnc
                 g  ∈ [0.58, 0.88], κnbr
                                     g   ∈ [0.08, 0.20], dlnc
                                                          g   ∈ [40, 179], dnbr
                                                                            g   ∈ [280, 699], ug ∈
   [0.36, 0.52];

 • neighbor-core: κlnc
                   g   ∈ [0.00, 0.08], κnbr
                                        g   ∈ [0.74, 0.97], dlnc
                                                             g   ∈ [280, 699], dnbr
                                                                                g   ∈ [8, 37], ug ∈
   [0.60, 0.74];

 • neighbor-distal: κlnc                nbr ∈ [0.70, 0.92], dlnc ∈ [260, 699], dnbr ∈ [72, 154], u ∈
                     g ∈ [0.00, 0.10], κg                    g                  g                 g
   [0.60, 0.74];

 • ANKRD42 controls: κlnc       nbr ∈ [0.00, 0.08], distances 200 to 699 bp, with six high-GC guides
                           g , κg
   ug ∈ [0.60, 0.72] and six low-GC guides ug ∈ [0.36, 0.50];

 • nontargeting controls: κlnc
                             g = κg
                                   nbr = 0, distances 600 to 1199 bp, with seven high-GC guides

   ug ∈ [0.60, 0.74] and seven low-GC guides ug ∈ [0.34, 0.48].


6.2   Pooled CRISPRi guide effect

The pooled-screen-scale guide effect is

                          ∆gc
                           g = max(ug − 0.58, 0)                                                 (9)
                         Igcore = 1{dnbr
                                     g   ≤ 42}                                                  (10)
                           L∗g = βlnc κlnc       nbr      gc         core
                                       g + βnbr κg + βgc ∆g + βcore Ig    ,                     (11)

with βlnc = −0.048, βnbr = −0.684, βgc = −0.80, and βcore = −0.16. The GC term creates guide-
intrinsic toxicity only above GC = 0.58. The core term is the first high-specificity failure mode:
tight KIN1 promoter-core guides are more toxic in the pooled CRISPRi screen than their measured
KIN1 knockdown alone would predict.
Replicate-specific observed LFCs are

                                          α = (0.03, 0.11, −0.06)                               (12)
                                                        2
                                       εgr ∼ N (0, 0.035 )                                      (13)
                                           ∗
                                    Lobs
                                     gr = Lg + αr + εgr .                                       (14)


6.3   Count generation and barcode swaps

Counts are generated from the observed replicate-level LFC:

                     N0gr ∼ max 250, round{LogNormal(log 1500, 0.222 )}
                                                                       
                                                                                                (15)
                                                 obs
                                                      
                     N10gr = max 15, round{N0gr 2Lgr } .                                        (16)

The analysis-normalized matched-control guide effect later uses
                                                                          
                           N10gr + 32                    N10hr + 32
              Lgr = log2
              e                         − median log2                 : h ∈ NTC .               (17)
                           N0gr + 32                     N0hr + 32



                                                   6

## Page 7

After generating all three replicate count columns, six barcode-swap pairs are applied to the count
table only:

         (g003, g067), (g040, g068), (g008, g055), (g015, g069), (g031, g074), (g050, g061).

The local-expression assay is not swapped. This makes count-expression disagreement an explicit
asymmetry-breaking signal rather than a hidden trick.


6.4   Local expression assay

For active guides,

                      Eglnc = max(0.03, 1 − κlnc  lnc
                                             g + ηg ),                ηglnc ∼ N (0, 0.042 )    (18)
                      Egnbr = max(0.03, 1 − κnbr  nbr
                                             g + ηg ),                ηgnbr ∼ N (0, 0.042 ).   (19)

For nontargeting controls, the target-expression readouts are centered near 1 with only measurement
noise:

                                   Eglnc = 1 + ηglnc ,       Egnbr = 1 + ηgnbr .               (20)

Housekeeping genes are generated as

                     HgRPLP0 = max(0.55, 1 + ηgRPLP0 ),             ηgRPLP0 ∼ N (0, 0.042 )    (21)
                     HgHPRT1 = max(0.55, 1 + ηgHPRT1 ),             ηgHPRT1 ∼ N (0, 0.042 ).   (22)

These readouts give the correct Stage-1 regressors: observed knockdown fractions 1 − Eglnc and
1 − Egnbr .


6.5   CasRx follow-up

CasRx is generated constructively as five guide panels with exact efficiencies and overlap values.
For each guide j,

                                       Dj = oj qj                                              (23)
                                       Mj = (1 − oj )qj                                        (24)
                                      cas,∗
                                    Yj      = βlnc Dj + βminor Mj + ζj ,                       (25)

with βminor = −0.30 and panel-specific symmetric deterministic jitter ζj of scale 0.002 to 0.003.
The visible follow-up value is then shifted by the plate offset:

                                           Yjcas = Yjcas,∗ + δp(j) .                           (26)

The exact panel definitions are:

 • plate A, near-pure dominant guides c01--c04: q = 0.56–0.62 and o = 0.93–0.96;

 • plate A, dominant guides with carryover c05--c08: q = 0.62–0.71 and o = 0.72–0.81;

 • plate C, minor-isoform guides c09--c12: q = 0.52–0.61 and o = 0.08–0.14;


                                                         7

## Page 8

• plate B, shared-exon guides c13--c16: q = 0.44–0.53 and o = 0.52–0.64;

 • plate C, low-overlap nuisance guides c17--c20: q = 0.21–0.30 and o = 0.03–0.09.

The per-plate offsets are δA = −0.074, δB = −0.041, and δC = −0.014. This is the second high-
specificity failure mode: the follow-up plate shift is real and plate-specific, so a single global bridge
offset is wrong.


6.6   Single-guide bridge assay

The bridge assay re-measures 18 clean pooled guides on the same shifted follow-up scale as CasRx.
For each plate, the bridge deliberately mixes guide classes so it cannot be interpreted as a direct
KIN1 or transcript-only assay:

 • plate A: one shared-promoter guide, one lnc-exonic guide, one neighbor-core guide, one alt-
   TSS-misassigned guide, one ANKRD42 control, one NTC;

 • plate B: one shared-promoter guide, one lnc-exonic guide, one neighbor-distal guide, one alt-
   TSS-misassigned guide, one ANKRD42 control, one NTC;

 • plate C: one shared-promoter guide, one lnc-exonic guide, one neighbor-core guide, one
   neighbor-distal guide, one ANKRD42 control, one NTC.

Swapped guide IDs are excluded from bridge selection. The follow-up bridge value for guide g on
plate p is
                                   Ygbridge = L
                                              e g + δ p + ξg ,                             (27)

where Le g is the observed pooled matched-control guide effect and ξg is a small symmetric deter-
ministic jitter of scale 0.003. This bridge is the evidence that lets a careful analyst infer δp without
being told how.


7     Analyst Walkthrough
7.1   Step 0: Start with the assay geometry

Begin by checking what the released surface actually contains. There are 80 pooled guides,
20 CasRx guides, 18 bridge guides, 14 NTCs, and 12 ANKRD42 nonessential controls. The
bridge assay is balanced across plates (6/6/6), and the CasRx panel is visibly structured by both
major isoform overlap and plate id. If this first inventory is skipped and the analysis jumps
directly into the nominal LINC473 guide means, it lands near nominal target mean = −0.339356,
which incorrectly triggers advance target = 1.
for f in files:
    df = pd.read_csv(f, sep="\t")
    print(f, df.shape, df.columns.tolist())
print(guide_followup["plate_id"].value_counts())
print(casrx_followup["plate_id"].value_counts())




                                                   8

## Page 9

Figure 2: Initial assay overview. Each point is a pooled CRISPRi guide plotted by distance to the
LINC473 and KIN1 transcription start sites (TSS; bp, base pairs). Color encodes mean-centered log2 growth
fold-change (LFC): redder points are more depleted and bluer points are less depleted or enriched. The gray
dashed diagonal is the equal-distance line where a guide is equally far from the two TSSs. The spatial pattern
shows why LINC473/KIN1 locus geometry and follow-up plate identity must be checked before using nominal
guide means.


7.2    Step 1: Detect the swapped guides before estimating the local model

The first tempting move is to regress pooled growth on measured LINC473 and KIN1 knockdown
immediately. That looks reasonable, but on this released dataset it targets the wrong pairing
because six count-level barcode-swap pairs break the count-expression relationship. If the Stage-1
model is fit before swap removal, the estimated KIN1-mediated effect is only −0.497747, far from
the reference −0.638492.
The diagnostic is visible if you fit a first-pass local model, compute residuals, and look for guides
that are impossible under their measured expression. Using the full local model
                            e g ∼ 1 + ∆gc + I core + (1 − E lnc ) + (1 − E nbr ),
                            L          g     g             g              g

the residual rule flags eight guide rows: g003, g015, g040, g050, g055, g061, g068, and g069, all
with robust z-scores > 4. These are not all members of all six planted pairs; rather, they are the
pair members whose count-expression contradiction is large enough to be detected by the released-
data residual rule. The point is not to guess the exact swap mechanism from the prompt; the
point is that the released data contain a strong cross-modal contradiction, and a robust residual
diagnostic exposes the affected rows [8].

                                                      9

## Page 10

beta0 = np.linalg.lstsq(X0, y0, rcond=None)[0]
resid0 = y0 - X0 @ beta0
sigma = median_abs_deviation(resid0) / 0.6745
keep = np.abs(resid0 - np.median(resid0)) < 4 * sigma




Figure 3: Swap detection. Blue circles are guides consistent with their local-expression measurements,
red crosses are barcode-swapped guide rows flagged by the robust residual diagnostic, and the black dashed
diagonal is the identity reference where expression-predicted LFC equals count-observed LFC. LFC means
log2 fold-change. Points far from the identity line are count-expression contradictions rather than random
noise. Removing them is not a cosmetic QC step: it moves the neighbor-mediated estimate from −0.497747
to the correct neighborhood near −0.64.


7.3   Step 2: Fit the pooled-screen local model with both nuisance terms

After removing the swapped guides, you still cannot read the KIN1 effect off a direct slope. Two
visible nuisances remain.
First, high-GC controls drift downward even though they do not target either locus. Omitting the
max(GC − 0.58, 0) term moves the KIN1-mediated estimate to −0.715906, because GC-rich local
guides inherit guide-intrinsic toxicity that is not caused by KIN1 repression.
Second, KIN1 promoter-core guides are more depleted than distal KIN1 guides even after accounting
for measured KIN1 repression. In the released data, the mean pooled matched-control LFC is
−0.6706 for visible core guides and −0.4718 for distal KIN1 guides. If you omit the core indicator,
the neighbor estimate shifts to −0.719684.



                                                   10

## Page 11

Figure 4 is the visual check for this Stage-1 model choice. It does not use hidden construction
labels: the left panel uses the released nominal target field and the measured local-expression
knockdowns to show that nominal LINC473 guides do not define a single transcript-only axis. The
right panel uses released guide GC and distance-to-KIN1-TSS fields to show why GC excess and
promoter-core status must be carried as nuisance terms rather than folded into the KIN1 coefficient.
At this point, the Stage-1 estimator is a linear guide-level model with the variables needed to make
the target identifiable:
               e g = β0 + βgc ∆gc
               L                          core
                               g + βcore Ig    + βlnc (1 − Eglnc ) + βnbr (1 − Egnbr ) + ϵg .     (28)

Refit this model on the non-swapped guides and take βbnbr as the pooled-screen-scale neighbor effect.
X = np.c_[np.ones(n), gc_excess, is_neighbor_core, kd_lnc, kd_nbr]
beta = np.linalg.lstsq(X[keep], y[keep], rcond=None)[0]
neighbor_mediated_lfc = beta[4]




Figure 4: Stage-1 model rationale. Left: each point is a pooled CRISPR interference (CRISPRi) guide
plotted by measured LINC473 knockdown and measured KIN1 knockdown from the released local-expression
assay; colors encode the released nominal target field. Nominal LINC473 guides span multiple measured
knockdown patterns, so the Stage-1 model should use measured LINC473 and KIN1 repression rather than
nominal labels alone. Right: the pooled-screen growth LFC summaries use only released guide GC and
KIN1-distance fields to show why the Stage-1 local model also needs guide GC excess and KIN1 promoter-
core status. High-GC controls drift below low-GC controls, and KIN1 guides within 42 bp of the KIN1 TSS
are more depleted than distal KIN1 guides before adjustment.




                                                    11

## Page 12

Figure 5: Residual diagnostics. Each point is a non-swapped active pooled CRISPRi guide after fitting
the Stage-1 local model with GC excess, KIN1 promoter-core status, LINC473 knockdown, and KIN1 knock-
down. The gray dashed horizontal line is zero residual; residuals are observed minus fitted mean-centered
log2 growth LFC. Once swaps are removed and the GC/core nuisance structure is included, the remaining
residuals are small and the KIN1 coefficient stabilizes at the correct pooled-screen-scale value.


7.4   Step 3: Do not collapse CasRx to a one-axis guide average

Now turn to the transcript-specific effect. The prompt asks for the pooled-screen-scale effect of
fully knocking down the dominant LINC473 transcript, not the average raw CasRx guide LFC. If
you average CasRx guides naively, you get −0.124960, which is much too negative. If you calibrate
only roughly but keep a one-axis dominant-only fit, you get −0.092208, still too negative.
The reason is visible in the CasRx design. The plate means are nearly flat: plate A = −0.1277,
plate B = −0.1152, plate C = −0.1270, even though the average dominant-overlap is 0.855,
0.580, and 0.085 on those three plates. That is not evidence that dominant-overlap is irrelevant; it
is evidence that plate shifts and non-dominant toxicity confound the raw averages.
So define
                                   Dj = oj qj ,    Mj = (1 − oj )qj ,
and keep both. This is the minimal model consistent with the visible assay geometry.
cas["eff_dom"] = cas["major_isoform_overlap"] * cas["knockdown_efficiency"]
cas["eff_minor"] = (1 - cas["major_isoform_overlap"]) * cas["knockdown_efficiency"]




                                                   12

## Page 13

Figure 6: CasRx follow-up geometry. Points are RNA-targeting CasRx guides colored and directly
labeled by follow-up plate: blue (plate A), orange (plate B), and green (plate C). The x-axis is effective
dominant-transcript knockdown, computed as dominant-isoform overlap times guide knockdown efficiency.
The left panel shows raw follow-up growth LFC and the gray dotted naive one-axis slope; the inset lists the
bridge-derived plate offsets that make high-overlap guides on plate A incomparable to low-overlap guides on
plate C on the raw scale. The right panel subtracts the bridge offset and the fitted non-dominant-transcript
component, leaving the dominant-axis growth LFC and the red dashed dominant-transcript slope used for
lncrna specific lfc.


7.5    Step 4: Estimate per-plate offsets from the bridge assay

The bridge assay is the cleanest explicit Stage-3 clue. The same clean pooled guides were re-
measured on each follow-up plate, and the bridge follow-up values are almost perfectly rank-
preserving relative to pooled-screen LFCs (r = 0.9966). But the intercept is not shared across
plates. The observed median bridge offsets are

                     δbA = −0.073999,        δbB = −0.041003,       δbC = −0.013987.

Each plate mixes controls and active guides, and the within-plate bridge deltas stay tight across
those mixed classes, which is the key asymmetry-breaking signal: the plate shift behaves like a
genuine follow-up intercept rather than a class-specific biology effect. If calibration is skipped
entirely, the dominant CasRx coefficient is −0.181311. If a single global offset is used, it improves
to −0.118823, but that is still outside tolerance. This is the same batch-effect logic that appears
broadly in high-throughput assays [9]; the bridge design is also conceptually related to bridge-
sample calibration strategies [10]. On this released dataset, a two-axis CasRx regression with plate
fixed effects also recovers βbdom ≈ −0.04808, so the bridge is not the only algebraic recovery route.
Its role is to make those plate terms scientifically interpretable as pooled-to-follow-up scale shifts
rather than arbitrary nuisance intercepts.
bridge["delta"] = bridge["growth_followup_lfc"] - bridge["pooled_norm_lfc"]
plate_offsets = bridge.groupby("plate_id")["delta"].median()
casrx_cal = casrx["growth_lfc"] - casrx["plate_id"].map(plate_offsets)




                                                    13

## Page 14

Figure 7: Bridge calibration. Points are bridge guides colored by plate, matching the legend. The x-axis
is the pooled CRISPRi guide LFC and the y-axis is the single-guide follow-up LFC for the same guide.
Dashed lines are plate-specific calibration lines of the form follow-up LFC = pooled LFC +δp , with δp shown
in the legend for each plate. The vertical separation among dashed lines is the plate offset, which explains
why raw or globally calibrated CasRx produces a much too negative transcript effect.


7.6    Step 5: Fit the final transcript model and assemble the answer

After correcting the plate shift, zero dominant and zero non-dominant knockdown should imply
zero pooled-screen-scale effect, so fit the calibrated CasRx model through the origin:

                                  Yjcas,cal = βdom Dj + βminor Mj + ηj .                               (29)

In the released data, the raw two-axis fit gives (βbdom , βbminor ) = (−0.181311, −0.319481). After
correct per-plate calibration using the bridge-derived offsets, the calibrated dominant coefficient
becomes the requested transcript-specific effect.
The final answer fields are therefore assembled as:

                  neighbor mediated lfc = βbnbr                                                        (30)
                    lncrna specific lfc = βbdom                                                        (31)
                           advance target = 1{lncrna specific lfc ≤ −0.08 ∧
                                                  neighbor mediated lfc > −0.25}.                      (32)

The realized answer values and tolerance rules are listed in the answer-field table above. The full
shortcut outputs are reported in the ablation table.



                                                    14

## Page 15

8     Estimand
The case study has two requested estimands and one deterministic decision rule.
First, the pooled-screen-scale neighbor-mediated effect is the KIN1 coefficient in the correctly spec-
ified local pooled CRISPRi model:
                                                   pooled
                                          θnbr = βnbr     ,                                       (33)
         pooled
where βnbr      is the coefficient multiplying measured KIN1 knockdown after swap removal and
after adjusting for guide GC excess, the promoter-core nuisance term, and concomitant LINC473
knockdown.
Second, the transcript-specific effect is the dominant-axis coefficient in the plate-calibrated CasRx
model:
                                                      cal
                                              θlnc = βdom ,                                       (34)
       cal is the pooled-screen-scale effect of one unit of dominant-transcript knockdown after
where βdom
removing plate-specific follow-up offsets using the bridge assay.
The binary decision is
                               θadvance = 1{θlnc ≤ −0.08 ∧ θnbr > −0.25}.                        (35)

These estimands are not the same as the naive nominal-guide means or the raw CasRx averages.
Those alternatives fail because they mix transcript and locus effects or compare follow-up measure-
ments across plates without calibration.


9     Estimator
9.1   Stage 1: pooled local model after swap QC

Start from the matched-control pooled guide effect
                         3                                                  
               eg = 1
                         X         N10gr + 32                        N10hr + 32
               L            log2                − medianh∈NTC log2                 .             (36)
                    3              N0gr + 32                         N0hr + 32
                         r=1


Define observed knockdown fractions

                         blnc
                         κ              lnc
                           g = max(1 − Eg , 0),          bnbr
                                                         κg   = max(1 − Egnbr , 0).              (37)

Fit the first-pass model
                      e g = β0 + βgc ∆gc + βcore I core + βlnc κ
                      L                                        blnc       bnbr
                                      g           g              g + βnbr κ g + ϵg ,             (38)

                                                                  ϵg − m|), robust scale s =
then compute residuals ϵbg , the median residual m, MAD = median(|b
MAD/0.6745, and retain
                                    K = {g : |b
                                              ϵg − m| < 4s} .                            (39)
Refit the same linear model on g ∈ K. The Stage-1 estimator is

                                              θbnbr = βbnbr .                                    (40)



                                                    15

## Page 16

9.2   Stage 2: CasRx effective-knockdown axes

For each CasRx guide j, define

                                  Dj = oj qj ,       Mj = (1 − oj )qj .                          (41)

The implementation uses qj ≥ 0.14 as a low-activity guardrail; in the realized released data this
retains all 20 CasRx guides because the minimum visible knockdown efficiency is 0.21. The impor-
tant point is not the guardrail itself; it is that the estimator keeps the visible two-axis geometry
rather than collapsing everything to a single guide average.


9.3   Stage 3: bridge calibration and calibrated transcript fit

For each bridge guide g on plate p(g), compute
                                          n                        o
                             δbp = median Ygbridge − L
                                                     e g : p(g) = p .                            (42)

Then calibrate CasRx back to pooled-screen scale:

                                        Yjcas,cal = Yjcas − δbp(j) .                             (43)

Finally fit the no-intercept model

                                 Yjcas,cal = βdom Dj + βminor Mj + ηj .                          (44)

The Stage-3 estimator is
                                              θblnc = βbdom .                                    (45)
The no-intercept specification is part of the estimand contract: after bridge calibration, zero effec-
tive knockdown on both transcript axes should imply zero pooled-screen-scale effect.
Several numeric choices in this reference estimator are operational conventions supported by the
released data rather than universal CRISPRi or CasRx constants. The +32 count pseudocount
stabilizes guide-level log-fold changes at the observed count depth; NTC median centering removes
replicate-level screen shifts; the 4×MAD residual rule is a robust cross-modal swap diagnostic [8];
the GC excess threshold 0.58 and KIN1 core cutoff 42 bp are visible guide-geometry terms; clipping
expression-derived knockdown at zero prevents expression noise from creating negative knockdown;
the qj ≥ 0.14 CasRx guardrail is inactive in this realized instance because the minimum visible
knockdown efficiency is 0.21; and the no-intercept CasRx fit encodes the calibrated zero-knockdown
baseline.




                                                    16

## Page 17

10     Decision-Point and Ablation Walkthrough
     The table below combines the full ablation suite with the stage at which each shortcut fails. The public target and tolerance windows are
     listed in the answer-field table above; rows fail when any numeric value exceeds tolerance or when the decision code flips. For compactness,
     the quantitative-output column abbreviates lncrna specific lfc as lnc, neighbor mediated lfc as nbr, and advance target as
     advance.

     Decision point       Analysis / ablation               Quantitative output                   Pass?   Failure point   Why the approach is wrong
     Reference pipeline   correct three stage               lnc -0.048012 (0.00), nbr -0.638492   yes     none            Reference swap-QC,
                                                            (0.00), advance 0                                             GC/core-adjusted CRISPRi
                                                                                                                          model, two-axis CasRx fit,
                                                                                                                          and plate bridge calibration.
     Target-equivalent    two-axis CasRx with plate fixed   lnc -0.048080 (0.01), nbr -0.638492   yes     none            Estimates plate shifts
     check                effects                           (0.00), advance 0                                             directly in the same two-axis
                                                                                                                          CasRx model rather than
                                                                                                                          using the bridge-derived
                                                                                                                          median offsets; the released
                                                                                                                          target is unchanged.
     Swap QC              no swap correction                lnc -0.048012 (0.00), nbr -0.497747   no      Stage 1         Leaves barcode-swapped
17                                                          (4.69), advance 0                                             pooled guides in the local
                                                                                                                          model.
     Guide nuisance       no gc adjustment                  lnc -0.048012 (0.00), nbr -0.715906   no      Stage 1         Confounds guide GC
                                                            (2.58), advance 0                                             toxicity with
                                                                                                                          neighbor-mediated effect.
     Promoter-core        no core term                      lnc -0.048012 (0.00), nbr -0.719684   no      Stage 1         Treats KIN1 promoter-core
     nuisance                                               (2.71), advance 0                                             pooled-only toxicity as
                                                                                                                          ordinary knockdown.
     Target definition    nominal target mean               lnc -0.339356 (29.13), nbr 0.000000   no      Stage 1         Uses nominal LINC473 mean
                                                            (21.28), advance 1                                            rather than matched-control
                                                                                                                          local modeling.
     Target definition    top4 nominal guides               lnc -0.621047 (57.30), nbr 0.000000   no      Stage 1         Selects the most toxic
                                                            (21.28), advance 1                                            nominal guides rather than
                                                                                                                          estimating transcript-specific
                                                                                                                          effect.
     Local model          lnc only regression               lnc 0.065412 (11.34), nbr 0.000000    no      Stage 1         Ignores neighboring-gene
                                                            (21.28), advance 0                                            collateral repression.

## Page 18

Decision point       Analysis / ablation              Quantitative output                    Pass?   Failure point   Why the approach is wrong
     Post-treatment       post expr mediation              lnc 0.065379 (11.34), nbr 0.000000     no      Stage 1         Conditions on LINC473
     mediator                                              (21.28), advance 0                                             expression alone and
                                                                                                                          collapses the local model, so
                                                                                                                          KIN1 collateral repression is
                                                                                                                          not estimated.
     TSS geometry         nearest tss grouping             lnc -0.221817 (17.38), nbr -0.375738   no      Stage 1         Uses nearest-TSS grouping
                                                           (8.76), advance 0                                              despite alternative promoter
                                                                                                                          usage.
     Neighbor-only        neighbor only plus nominal lnc   lnc -0.339356 (29.13), nbr -0.660163   no      Stage 1         Gets the neighbor scale close
     shortcut                                              (0.72), advance 0                                              while leaving the transcript
                                                                                                                          estimate nominal and wrong.
     TSS geometry         proximal minus distal linc473    lnc -0.060638 (1.26), nbr -0.429687    no      Stage 1         Treats promoter distance as
                                                           (6.96), advance 0                                              true transcript knockdown.
     Target definition    lnc exonic only mean             lnc -0.057644 (0.96), nbr 0.000000     no      Stage 1         Ignores the
                                                           (21.28), advance 0                                             neighbor-mediated
                                                                                                                          component of the pooled
                                                                                                                          screen.
     Distance proxy       distance proxy model             lnc 0.051909 (9.99), nbr -0.605929     no      Stage 1         Substitutes genomic distance
                                                           (1.09), advance 0                                              for measured knockdown
18                                                                                                                        and collateral structure.
     Replicate            pooled raw mean no center        lnc -0.365769 (31.78), nbr 0.000000    no      Stage 1         Leaves replicate-specific
     normalization                                         (21.28), advance 1                                             control baselines uncentered.
     CasRx estimator      casrx unweighted mean            lnc -0.124960 (7.69), nbr 0.000000     no      Stage 2         Collapses heterogeneous
                                                           (21.28), advance 1                                             CasRx guide effects into an
                                                                                                                          unweighted mean.
     CasRx estimator      casrx_calibrated_mean_no_        lnc -0.036451 (1.16), nbr 0.000000     no      Stage 2         Calibrates the mean but
                          standardize                      (21.28), advance 0                                             does not standardize
                                                                                                                          dominant/non-dominant
                                                                                                                          knockdown axes.
     CasRx estimator      dominant only one axis           lnc -0.092208 (4.42), nbr 0.000000     no      Stage 2         Forces dominant and
                                                           (21.28), advance 1                                             non-dominant transcript
                                                                                                                          effects into one slope.
     Bridge calibration   global bridge offset             lnc -0.118823 (7.08), nbr -0.638492    no      Stage 3         Uses one bridge offset
                                                           (0.00), advance 0                                              despite plate-specific
                                                                                                                          follow-up shifts.
     CasRx controls       plate blind high overlap mean    lnc -0.069447 (2.14), nbr 0.000000     no      Stage 2         Treats low-overlap guides as
                                                           (21.28), advance 0                                             plate-blind pseudo-controls.
     Transcript geometry minor isoform only                lnc -0.127050 (7.90), nbr 0.000000     no      Stage 2         Uses the wrong isoform
                                                           (21.28), advance 1                                             subset for the
                                                                                                                          transcript-specific estimate.

## Page 19

Decision point       Analysis / ablation           Quantitative output                    Pass?   Failure point    Why the approach is wrong
      CasRx shortcut       top toxic casrx guides        lnc -0.167650 (11.96), nbr 0.000000    no      Stage 2          Selects toxic CasRx guides
                                                         (21.28), advance 1                                              instead of modeling effective
                                                                                                                         knockdown.
      Promoter-core        direct kin1 core guides       lnc -0.110450 (6.24), nbr -0.670555    no      Stage 1          Treats KIN1 core-guide
      shortcut                                           (1.07), advance 0                                               toxicity as direct neighbor
                                                                                                                         effect.
      Bridge calibration   no plate calibration          lnc -0.181311 (13.33), nbr -0.638492   no      Stage 3          Leaves plate-specific CasRx
                                                         (0.00), advance 0                                               follow-up offsets
                                                                                                                         uncorrected.
      Bridge calibration   casrx all mean no cal         lnc -0.124960 (7.69), nbr 0.000000     no      Stages 2–3       Combines CasRx mean
                                                         (21.28), advance 1                                              collapse with no bridge
                                                                                                                         calibration.
      Compound omission no swap no plate                 lnc -0.181311 (13.33), nbr -0.497747   no      Stages 1 and 3   Leaves both pooled-guide
                                                         (4.69), advance 0                                               swaps and plate-specific
                                                                                                                         follow-up offsets unresolved.

     Table 2: Unified decision-point and ablation walkthrough for the CRISPRi/CasRx transcript-versus-locus problem. Parentheses report tolerance-
     scaled absolute error for the two numeric fields.

19

## Page 20

References
 [1] Radzisheuskaya A, Shlyueva D, Müller I, Helin K. Optimizing sgRNA position markedly im-
     proves the efficiency of CRISPR/dCas9-mediated transcriptional repression. Nucleic Acids
     Research. 2016;44(18):e141. DOI: 10.1093/nar/gkw583.

 [2] Liu SJ, Horlbeck MA, Cho SW, et al. CRISPRi-based genome-scale identification of functional
     long noncoding RNA loci in human cells. Science. 2017;355(6320):eaah7111. DOI: 10.1126/sci-
     ence.aah7111.

 [3] Engreitz JM, Haines JE, Perez EM, et al. Local regulation of gene expression by lncRNA
     promoters, transcription and splicing. Nature. 2016;539:452–455. DOI: 10.1038/nature20149.

 [4] Montero JJ, Trozzo R, Sugden M, et al. Genome-scale pan-cancer interrogation of lncRNA
     dependencies using CasRx. Nature Methods. 2024;21(4):584–596. DOI: 10.1038/s41592-024-
     02190-0.

 [5] Replogle JM, Bonnar JL, Pogson AN, et al. Maximizing CRISPRi efficacy and accessibility with
     dual-sgRNA libraries and optimal effectors. eLife. 2022;11:e81856. DOI: 10.7554/eLife.81856.

 [6] Konermann S, Lotfy P, Brideau NJ, et al. Transcriptome engineering with RNA-targeting type
     VI-D CRISPR effectors. Cell. 2018;173(3):665–676.e14. DOI: 10.1016/j.cell.2018.02.033.

 [7] Wessels HH, Mendez-Mancilla A, Guo X, et al. Massively parallel Cas13 screens reveal princi-
     ples for guide RNA design. Nature Biotechnology. 2020;38:722–727. DOI: 10.1038/s41587-020-
     0456-9.

 [8] Leys C, Ley C, Klein O, Bernard P, Licata L. Detecting outliers: Do not use standard deviation
     around the mean, use absolute deviation around the median. Journal of Experimental Social
     Psychology. 2013;49(4):764–766. DOI: 10.1016/j.jesp.2013.03.013.

 [9] Leek JT, Scharpf RB, Bravo HC, et al. Tackling the widespread and critical impact of
     batch effects in high-throughput data. Nature Reviews Genetics. 2010;11:733–739. DOI:
     10.1038/nrg2825.

[10] Xia Q, Thompson JA, Koestler DC. Batch effect reduction of microarray data with dependent
     samples using an empirical Bayes approach (BRIDGE). Statistical Applications in Genetics
     and Molecular Biology. 2021;20(4–6):101–119. DOI: 10.1515/sagmb-2021-0020.




                                                20
