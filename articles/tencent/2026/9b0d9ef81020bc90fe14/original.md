# HyDeNovo-1.0 Technical Report

Source: https://raw.githubusercontent.com/Tencent-Hunyuan/Hyra-results/main/AI4Science/hydenovo/HyDeNovo_Technical_Report.pdf

## Page 1

2026-12-22




                         HyDeNovo-1.0 Technical Report

                                                  Hyra Team

                                                   Abstract
        HyDeNovo-1.0 is a general-purpose model for biomolecular design that jointly gener-
        ates protein sequences and all-atom structures. It can generate a protein from its length
        alone, build a scaffold around a catalytic motif or design interfaces with proteins, small
        molecules and DNA. A generative ﬂow updates each Cα position together with a ﬁxed-
        length vector encoding residue identity and local geometry. Multimodal preference
        training compares designs for the same molecular context across tasks with different
        scoring criteria. We evaluated 33,600 designs using AlphaFold 3 (AF3). AF3-based com-
        putational pass rates give the fraction of all attempts meeting each task’s geometric and,
        where applicable, conﬁdence thresholds. At 200 attempts per condition, at least one
        design passed in 167 of 168 conditions. HyDeNovo-1.0 covered all 24 protein targets
        with either backbone or all-atom input, with pass rates of 32.0% and 29.2%, respectively.
        Binding and catalysis require experimental validation.
            Open source     github.com/Tencent-Hunyuan/Hyra-results/tree/main/AI4Science/hydenovo

a Supplied backbone         b HyDeNovo-1.0 design             c AF3 prediction         d Chain interface




    A 128 aa   B 87 aa       Sequences and 3D structure            Cα RMSD 0.88 Å         51 interface residues

A protein complex in the shape of Hy. a, We used Hy4 (a language model) to generate draft backbone coordinates
for the helices and connecting loops. b, Given this two-chain backbone in mmCIF format, HyDeNovo-1.0 designed
both sequences and reﬁned the all-atom structure. c, AF3 predicted the complex from the sequences alone. We
aligned both chains to the design in a single ﬁt. d, Dashes mark possible polar contacts. The count includes all
residues with a heavy atom within 4.2 Å of the other chain.


1 Introduction

Constraints on protein design can range from chain length alone to the precise positions of individual
atoms (Fig. 1a). In an enzyme, for example, the fold must bring residues that are far apart in sequence
into a precise arrangement at the active site. The identities of those residues in turn determine which
side chains can pack together and which folds are accessible.
A common strategy is to generate a backbone and then ﬁnd sequences that ﬁt it, as in workﬂows com-
bining RFdiffusion with ProteinMPNN (Watson et al., 2023; Dauparas et al., 2022). Recent methods
also model individual atoms, accommodate several molecular classes or search among candidate de-
signs (Corley et al., 2026; Butcher et al., 2026; Stark et al., 2025; Protenix Team et al., 2025; Didi et al.,
2026; Pacesa et al., 2025). Joint generation must accommodate changes in molecular size. A single
amino acid substitution can change both the number of atoms and the space they occupy.
HyDeNovo-1.0 represents each residue by its Cα position and a 32-dimensional vector, regardless of
atom count. A molecular tokenizer learns to encode residue identity and local geometry using signals
from sequence and structure models. The generative ﬂow updates positions and vectors together, so the
shape of a pocket can change as the model chooses the side chains that line it. A decoder recovers the
sequence and atomic coordinates (Fig. 1b,c).



                                                          1

## Page 2

HyDeNovo-1.0 Technical Report                                                                             Hyra Team



A design can recover a fold yet misplace an interface. Multimodal preference training compares designs
in the same molecular context, allowing each of 126 tasks to use its own criteria (Section 2.4).
Only HyDeNovo-1.0 covered all 24 protein targets with both backbone and all-atom inputs (Table 2).
Across the 77 ligand targets, 2,215 structural clusters contained a design that passed the strict test (Fig. 1d
and Table A2).
Protein features retained information about binding sites after partner removal. A classiﬁer trained
without partners located these sites more accurately than one trained on intact complexes. In a separate
test without multimodal preference training, functional prompts raised the mean score for the requested
annotation, but we detected no enrichment among structurally similar proteins (Figs. 10 and 11).

Study design

We tested 24 proteins with two inputs each, 77 ligand tasks, 37 catalytic motifs and three DNA duplexes
with two inputs each (200 attempts per condition, Table 2).

Structural evaluation

AF3 (Abramson et al., 2024) predicted structures from the designed sequences and molecular context.
Root-mean-square deviation (RMSD) measures the displacement of corresponding atoms after align-
ment. Conﬁdence measures include predicted TM scores for the structure (pTM) or interface (ipTM)
and predicted aligned error (PAE) between partners. Missing scores count as failures (Appendix O).

Measure               Deﬁnition                                                Strict ligand criterion
Pass rate             Fraction of all attempts meeting every applicable        4,748 of 15,400 designs (30.8%)
                      criterion
Target coverage       Fraction of targets with at least one passing design     77 of 77 ligand targets
Cluster yield         Distinct Foldseek clusters with a pass, divided by all   2,215 clusters in 15,400 attempts
                      attempts                                                 (14.4%)


Inputs and scoring

Backbone input speciﬁes the target sequence and backbone coordinates. All-atom input adds side chains.
Both tests measure binder backbone RMSD after alignment on the target backbone.
For pocket design, we speciﬁed the ligand identities and left their coordinates free. The strict and DISCO
tests both assess protein backbone agreement. The strict test also assesses individual ligand atoms and
AF3 conﬁdence, whereas DISCO measures ligand-centre displacement. We clustered generated struc-
tures separately for each target with Foldseek (van Kempen et al., 2024) (Tables A1 and A2).

Effect of preference training

We compared HyDeNovo-1.0 with the same model before multimodal preference training (MPT). Both
underwent initial preference alignment and used the same decoder (Section 2.4, Tables 10 and A79).

Guide to the report
Molecular representation and training                                                                               4
Community benchmarks, temporal generalization and cross-predictor comparisons                                       7
Physical ﬁdelity, preference training and candidate selection                                                      16
Functional information and structural examples                                                                     20
Discussion                                                                                                         25
Detailed comparisons and ablations                                                                                 26
References                                                                                                         33
Supplementary information and index of analyses                                                                    34
Benchmark criteria and results by target                                                                           85




                                                         2

## Page 3

HyDeNovo-1.0 Technical Report                                                                                                                                  Hyra Team



 a Biomolecular design                                                               Designed chain         Protein partner           DNA           Ligand       Motif




                                                                            Catalytic motif scaffolding                                    ADP pocket




                                 800-residue monomer
                     N terminus                       C terminus
                                                                            Protein–protein interface                               Protein–DNA interface

 b Residue representation                                               c Joint generation of sequence and structure


                C position                           Side chain
                                                                                                                Decoding




                           32-dimensional residue vector                           Flow generator                                           Bio-VA-VAE
                      Amino acid identity and local geometry             Updates C positions and vectors                        Sequence and atomic coordinates


 d Diversity across 77 ligand tasks                                                Passing designs (4,748)                     Clusters with a pass (2,215)

                     150




  Count per target
                     100

                      50

                        0
                            1              10                 20           30                 40                   50                 60                 70              77
                                                     Ligand targets ranked by number of passing designs (200 attempts per target)

 e Monomer self-consistency                                             f Target coverage at increasing pass-count thresholds
                                Overall, 70.3% (135/192)                                          Conditions with at least the indicated number of passes Mean
                     100                                                                             1         5        10         25      50       100 pass (%)
                                                                                PPI, BB input      24/24    22/24       19/24     18/24     11/24      6/24       32.0




 AF3 pass rate (%)
                      75                                                         PPI, AA input     24/24    22/24       19/24     18/24     10/24      4/24       29.2
                                                                                 Ligand, strict    77/77    74/77       70/77     61/77     45/77      16/77      30.8
                      50
                                                                                Catalytic motif    36/37    28/37       22/37     17/37      7/37      3/37       15.0
                      25                                                        DNA, unfixed         3/3     2/3         0/3        0/3      0/3        0/3        3.0
                                                                                   DNA, fixed        3/3     1/3         0/3        0/3      0/3        0/3        2.0
                       0
                            100 150 250 400 500 600 700 800
                                    Chain length (residues)                      200 designs per condition, 167 of 168 conditions with at least one pass

Figure 1: HyDeNovo-1.0 designs protein sequences and structures together. a, Five computational designs
rendered from model outputs. The model designed the 800-residue monomer from chain length alone. Blue
ribbons in the other examples show the designed chain. Red sticks mark catalytic residues and gold highlights
small molecules, including adenosine diphosphate (ADP). b, The blue sphere marks a Cα atom in the monomer. A
32-dimensional vector encodes residue identity and local geometry. c, The ﬂow model updates positions and
vectors together. The Cα trace and all-atom view show the same C-terminal segment of the monomer. d, Each bar
shows the number of designs that passed the strict test for one ligand target with unﬁxed coordinates. The dark
segment counts distinct clusters containing a pass. Foldseek clustered all 200 designs per target (Table A2). e,
Fraction of monomers whose backbones matched AF3 predictions within 1.5 Å RMSD (24 per length, 95% Wilson
intervals, Table A15). f, Each cell gives the fraction of target conditions reaching the indicated number of passes in
200 attempts. Shading follows that fraction. The rightmost column gives the mean pass rate across conditions. For
protein interfaces (PPI), BB and AA denote backbone and all-atom inputs. Rates and coverage use the benchmark
criteria (Table 2).



                                                                                        3

## Page 4

HyDeNovo-1.0 Technical Report                                                                                        Hyra Team



2 A shared representation for sequence and structure

A residue representation for joint design must preserve enough detail to reconstruct each atom while
allowing the generator to model how residues ﬁt together. In HyDeNovo-1.0, the generator updates each
Cα position and its residue vector using information from other residues and, when present, a molecular
partner. The Bio-VA-VAE tokenizer decodes the ﬁnal vectors and positions into a sequence and an all-
atom structure (Fig. 2a). The generator and tokenizer together contain 471.0 million parameters.

2.1   Sequence and structure information in residue vectors

Bio-VA-VAE is a variational autoencoder (Kingma and Welling, 2014) that encodes residue identities,
coordinates and bonds in 32 dimensions per residue. It represents canonical and noncanonical amino
acids, glycans, DNA and RNA in this way (Fig. 2b). During reconstruction, non-polymer ligands bypass
the tokenizer and retain their input coordinates. We therefore evaluate reconstruction of the surrounding
protein separately from preservation of ligand geometry (Table A63).
In the tokenizer trained without feature alignment, 19 of the 32 dimensions were active on 640 complexes
held out by date. To encourage the representation to capture both sequence and structural information,
we adapted an approach from computer vision (Yao et al., 2025). We trained a tokenizer from scratch to
align its residue vectors with structural features from Boltz-2 (Passaro et al., 2025) and sequence features
from ESM2-650M (Lin et al., 2023), keeping both teacher models ﬁxed. All 32 dimensions were active
after alignment, and linear probes recovered more information from both teachers (Table 1).
Reconstruction accuracy and early ﬂow loss favoured different representations. The aligned tokenizer
reconstructed noncanonical amino acids and glycans more accurately but had slightly higher aggregate
coordinate error. In a matched comparison over 600 steps, ﬂow models trained on the aligned represen-
tation achieved lower losses for both backbone positions and residue vectors. These losses characterize
early learning with tokenizers trained for different durations. The structural benchmarks provide a
separate measure of design success (Supplementary Section N.1).

Table 1: Tokenizer alignment and early ﬂow loss. Both tokenizers were evaluated on the same 640 complexes.
Each ﬂow model saw the same sequence of 19,200 examples over 600 steps.

                              Latent geometry and teacher probes               All-atom RMSD (Å)        Downstream ﬂow loss
                           Noise    Active   eRank     Boltz-2       ESM2                                                  Signed
Tokenizer (updates)                                                          BF16    W8A8    W4A16        Cα   Latent
                              %        /32       µ         R2          R2                                                     vol.
Unaligned 32-D baseline
                            72.3        19     15.2     0.012        0.075   0.093   0.134    0.330    9.395   118.48      271.47
(400k)
Aligned BF16
                            13.6        32     30.9     0.463        0.596   0.104   0.115    0.218    8.066    97.39       38.17
(200k)
Aligned QAT-W8A8
                            13.9        32     30.9     0.462        0.595   0.105   0.110    0.187    8.035    97.65       38.17
(+10k)
Aligned QAT-W4A16
                            13.2        32     30.8     0.464        0.590   0.170   0.175    0.112    7.882    96.79       76.97
(+12k)
Reconstruction uses posterior means (τ = 0). W8A8 and W4A16 denote 8-bit and 4-bit weights with 8-bit and 16-bit activations,
respectively. QAT denotes quantization-aware training. Active dimensions have KL divergence above 0.1 nats. The R2 probes use the
leading 16 teacher components on 31 Boltz-2 and 127 ESM2 complexes.
Flow losses are means over steps 500–600 of the 600-step comparison. Signed-volume loss is reported as a magnitude. Parentheses
give tokenizer training steps, with a plus sign for additional QAT steps.




                                                                 4

## Page 5

HyDeNovo-1.0 Technical Report                                                                                                                                    Hyra Team



 a HyDeNovo-1.0 at inference                                  Latent vector           Residue          Pair        Context / function                  Tokenizer
                                     Condition                                                                        d
  Molecular context                                                    Residue features                                               Functional annotations
                                                                                                   ProDiT readouts
  Function prompt          FuncEmbed                                                               Without a prompt                   Contact probabilities
  GO, EC or InterPro                            Time
                       Residue vectors                                           c                                                             b           Sequence
                                                         Flow generator
                                                        213.8 M parameters               
                             ×                                                                      Flow                    Bio-VA-VAE
                        C positions                                                               update                    decoder
   Gaussian
    noise                                               14 alternating blocks
                                 ×                                                                                                                        Coordinates
                                                       60 flow steps

  Ligand coordinates                                          Non-polymer ligands bypass the tokenizer                                                    Unchanged


 b Bio-VA-VAE molecular tokenizer                                                               257.2 M parameters          •     Width 768        •    12 attention heads

   Polymer input                                   Mean                       ∼ ( , )                                                                Reconstruction
                           Encoder                                                                   Latent vectors             Decoder
                                                                              =+⊙
                           12 layers                                                                         ×                  12 layers
                                                          
   Atom positions,
  bonds and masks

                                                                 C positions            ×


 c Residue and pair updates in one cycle                                                                                        7 cycles per flow step       •     14 blocks

                                     Even block updates pairs                                            Odd block updates residues
   Residue                                                                                                                                                        Residue
                                            Residue stream
                                                                                                                          AdaLN-Zero           SwiGLU
                                                                                                                           attention
      ×                                                           Condition                           Gate                                                          ×
                                         ⊙ + +
                        Hybrid                                      ∈ℝ
                         write       Residue projections                                                                           Pair bias
      Pair                                                                                              Row / column                                               Pair
                                                                                                          attention
                                     TriMul              SwiGLU          Condition
                                     out / in                            modulation
                                                                                                                 Pair stream
    × ×                                                                                                                                                            × ×


 d ProDiT functional readouts                                                                                                               Without a functional prompt

                                                                                Whole structure                   Functional annotations
  Residue features                       FuncHead
                                                                                                                  Gene Ontology, Enzyme Commission
                                       Four-head pooling
                                                                                                                  and InterPro
                                                                                     5,120 terms


                                                                                  Per residue                     Contact channels
                                                                                                                      Protein interface
                                          SiteHead
          ×                                                                                                           Ligand pocket
                                     Contact probabilities
                                                                                                                      Nucleic acid
                                                                                     × channels                       Metal or catalytic site


Figure 2: Architecture of HyDeNovo-1.0. a, At ﬂow time t, the generator predicts a velocity vθ that updates the
latent vector zt and Cα position rt of each of N residues. The condition c combines the molecular context with an
optional functional prompt. After 60 steps, the decoder reconstructs the sequence and atomic coordinates. During
reconstruction, the autoencoder preserves non-polymer ligand coordinates. b, The Bio-VA-VAE encoder maps
each residue to a distribution over 32 latent dimensions. The decoder receives a sample from this distribution and
the Cα coordinates separately. c, In each cycle, residue features update the pair representation. Gated row and
column attention returns pair information to residues, and pair features bias residue attention. d, Without a
functional prompt, FuncHead pools residue features to predict annotations for the whole structure. SiteHead
predicts contacts for each residue. We evaluated three of its four channels, covering proteins, ligand pockets and
nucleic acids. Arrays are schematic (Supplementary Section N.1 and Table A40).




                                                                                     5

## Page 6

HyDeNovo-1.0 Technical Report                                                                     Hyra Team



2.2   Bidirectional exchange between residues and residue pairs

In HyDeNovo-1.0, residue features inform the representation of each pair, and the updated pair features
in turn inform the residues (Fig. 2c). In the AF3 Pairformer stack, pair features bias attention between
tokens, but individual token features do not update the pair representation (Abramson et al., 2024, Sup-
plementary Methods, Section 3.6).
Each pass through the generator comprises seven cycles. The even block combines features of residues
i and j with information about their relationships to other residues to update the pair (i, j). The odd
block then reads the row and column for residue i in the updated pair matrix. A gate controls how
much of this information enters the residue representation. Pair features also bias attention between
residues. A separate stream carries the design conditions. The tokenizer and generator share a reversible
transformation that standardizes residue vectors.
The ProDiT heads link this representation to function. FuncEmbed accepts Gene Ontology (GO), En-
zyme Commission (EC) and InterPro terms as prompts. In the absence of a prompt, FuncHead predicts
annotations for the whole structure and SiteHead estimates the probability that each residue contacts a
partner (Fig. 2d). We test which of these signals persist after partner removal in Section 5.

2.3   Learning a joint distribution of residue vectors and positions

Let x = (z, r ) denote the residue vectors and Cα coordinates. The condition c comprises the molecular
context and any functional prompt. During ﬂow pretraining, a conditional velocity ﬁeld vθ learns to
transport Gaussian noise x0 towards an encoded complex x1 along linear paths (Lipman et al., 2023).
The core ﬂow-matching objective, before weighting and auxiliary terms (Table A43), is
                                                               [                                ]
                  xt = (1 − t) x0 + tx1 ,   LFM = E x0 ,x1 ,t,c ∥vθ ( xt , t, c) − ( x1 − x0 )∥2 . (1)
Flow pretraining relied primarily on synthetic and distilled examples. As the context expanded from
256 to 640 tokens, the training mixture shifted towards experimental structures from the Protein Data
Bank (PDB) and PLINDER (Durairaj et al., 2024). Appendix H describes the training schedule and the
composition of each dataset.

2.4   Multimodal preference training

Fold recovery and interface placement require different scoring rules. Comparing designs within a
molecular context lets the generator learn from both outcomes without equating their numerical scores.
We used direct preference optimization (Rafailov et al., 2023) adapted to ﬂow matching (Flow-DPO) in
two successive rounds with different training pairs.
The ﬁrst round combined pairs sampled from the generator across ﬁve molecular tasks with curated
examples. We call this 200-update schedule standard alignment (Table A46). The resulting generator,
evaluated without the second round, is the No MPT comparison.
In the second round, multimodal preference training (MPT) expanded the dataset to 1,297 pairs across
126 tasks. To address the predominance of all-α monomers, the set included examples balanced by sec-
ondary structure. The remaining pairs covered nanobody loops, matched and shufﬂed DNA duplexes
and examples from ﬁve molecular tasks. MPT updated the generator while keeping the decoder ﬁxed
(Supplementary Section N.1).
In both rounds, the ﬁrst term of the loss rewards an increase in the score gap between preferred and
rejected designs (x + and x − ) relative to a reference model. The second term penalizes ﬂow-matching
error on x + . Together they give
                                 ( [                                             ])
               Lpref = −E log σ β (sθ − sref )( x + , c) − (sθ − sref )( x − , c) + αRPO LFM ( x + , c),  (2)
                         [                              ]
where sθ ( x, c) = −E t,ϵ ∥vθ ( xt , t, c) − ( x − ϵ)∥ is the negative mean squared velocity error. Both can-
                                                      2

didates share the noise and time sample (ϵ, t), and αRPO sets the weight of the supervised term.

2.5   Separating the effects of alignment and decoding

We varied decoder calibration and the duration of initial alignment independently to measure their
contributions to design quality (Table A27). The MPT comparison measured changes in pass rates and
fold composition (Section 4.4 and Tables 10 and A79).
AF3 contributed to preference labelling (Table A46), so agreement with AF3 can partly reﬂect the training
objective. We therefore compared targets withheld at different points in training and predictors with
different roles in labelling (Sections 3.2 and 3.4).


                                                     6

## Page 7

HyDeNovo-1.0 Technical Report                                                                   Hyra Team



3 Computational design across molecular targets

At 200 attempts per target condition, HyDeNovo-1.0 produced a passing design in 167 of 168 conditions.
Only one catalytic motif yielded no pass. We counted 133 incomplete AF3 evaluations as failures.
We matched targets, scoring rules and sampling depth across methods using the public RFD4-Proteina
benchmark (Corley et al., 2026). Table 2 separates one-shot generation from search and optimization.
Computational costs differed at the same sampling depth (Fig. 4c).

3.1   Pass rates and target coverage across molecular tasks

Protein interfaces. HyDeNovo-1.0 covered all 24 targets with either input. Other methods covered at
most 22 targets with backbone input and 21 with all-atom input (Fig. 4a). For HyDeNovo-1.0, 1,534 of
4,800 designs passed with backbone input (32.0%) and 1,402 of 4,800 with all-atom input (29.2%).
With all-atom input, the pass rate exceeded those of BoltzGen (4.8%), Proteina-Complexa (4.5%), RFdif-
fusion3 (3.6%) and the optimization method BindCraft (9.9%). All four differences remained signiﬁcant
after Holm correction across 19 paired tests (adjusted p = 0.0038 each, Table A4).
For the per-target comparison, we chose RFD4-Proteina High because it was the only other one-shot
method with results for both protein inputs. For each input, HyDeNovo-1.0 had a higher pass rate on
19 targets and a lower rate on ﬁve (Fig. 3b). The mean gains were 12.7 percentage points with backbone
input (95% paired bootstrap interval, 6.3 to 19.3) and 12.3 points with all-atom input (6.2 to 19.1, both
adjusted p = 0.0038). With backbone input, the difference from RFD4-Proteina Search (28.1%) was
inconclusive (adjusted p = 0.7811).

Ligand pockets. With ligand coordinates left free, HyDeNovo-1.0 covered all 77 targets under both
scoring rules. Of 15,400 designs, 4,496 passed both tests, 252 passed only the strict test and 6,706 passed
only DISCO (Fig. 4b). Under the strict criterion, pass rates were 30.8% for HyDeNovo-1.0, 4.0% for
BoltzGen and 3.6% for RFdiffusion3. Under DISCO the corresponding rates were 72.7%, 27.7% and
25.9%.
Relative to RFD4-Proteina High, the strict pass rate was 3.5 percentage points lower (adjusted p =
0.2114), whereas the DISCO pass rate was 8.1 points higher (adjusted p = 0.0038). Under DISCO,
HyDeNovo-1.0 also yielded more distinct clusters containing a pass per 100 attempts (25.6 versus 23.3,
adjusted p = 0.0012). With additional computation, RFD4-Proteina Search yielded more passing clusters
under both tests. Its advantage in pass rate was signiﬁcant only under the strict criterion (Tables A4
and A76).

Catalytic motifs and duplex DNA. Across 37 motifs from the Mechanism and Catalytic Site Atlas
(M-CSA) (Ribeiro et al., 2018), 1,112 of 7,400 designs passed (15.0%). The rate exceeded those of
AlphaProtein-novo (8.0%), RFdiffusion3 (3.3%) and RFdiffusion2 (0.8%, adjusted p = 0.0038 each). The
difference from RFD4-Proteina High (14.7%) was inconclusive. For duplex DNA, 18 of 600 designs
passed with unﬁxed coordinates and 12 of 600 with ﬁxed coordinates. Three duplexes provide little
basis for ranking methods.




                                                    7

## Page 8

HyDeNovo-1.0 Technical Report                                                                                                                                                                                 Hyra Team



   a Community benchmark                                                                                                                                              200 designs per target condition
                                                     PPI      PPI    Ligand              Ligand Catalytic                                              HyDeNovo-1.0 minus RFD4-Proteina High
     Pass rate (%)                                 BB input AA input strict              DISCO   motif
                                                                                                                                          20
     HyDeNovo-1.0                                      32.0          29.2        30.8     72.7         15.0
     RFD4-Proteina High                                19.3          16.9        34.3     64.7         14.7



                                                                                                                       Difference (pp)
     BoltzGen                                           —            4.8         4.0      27.7          —                                 10
     Proteina-Complexa                                  —            4.5         0.1      14.8         3.3
     RFdiffusion3                                       —            3.6         3.6      25.9         3.3                                     0
     AlphaProtein-novo                                  —             —           —        —           8.0
     RFdiffusion2                                       —             —           —        —           0.8
                                                                                                                                          -10
     RFD4-Proteina Search*                             28.1          —           46.6     76.4         18.7
                                                                                                                                                     PPI           PPI          Ligand          Ligand        Catalytic
     BindCraft*                                         —            9.9          —        —            —                                          BB input      AA input        strict         DISCO          motif
     Targets                                         24           24            77         77           37                     Δ (pp)               +12.7         +12.3          −3.5            +8.1          +0.3
     Attempts                                       4,800        4,800        15,400     15,400        7,400               95% CI                  6.3, 19.3     6.2, 19.1     −6.5, −0.3       4.5, 11.5     −2.0, 2.8
     HyDeNovo passes                                1,534        1,402        4,748      11,202        1,112               Holm P                  0.0038        0.0038         0.2114          0.0038         0.8013

   b Protein interfaces across 24 targets                                                                       HyDeNovo-1.0                             RFD4-Proteina High                 200 designs per target

            Backbone                        100
              input
                                            50
                  24/24



                            Pass rate (%)
                  22/24
                                             0

                 All-atom                   100
                  input
                                            50
                  24/24
                  21/24
                                             0
                                                   1
                                                  PD    AR
                                                          2     45
                                                                      din
                                                                         1    4
                                                                             F1     S6   rF7   rF21
                                                                                                       1
                                                                                                       tV       s9
                                                                                                                      Ag  AA
                                                                                                                             o                           Trk             H1                ra     ra     nr    l1
                                                                                                                                                                                                              pd
                                                                                                                                                                                                                     2
                                                                                                                                                                                                                    tie
                                                              CD                    SA   De          Be     Ca         BH    V                               A         GF A               il2    il7    uli
                                                    IFN              au     BB                De          Sp      Cb   R2
                                                                                                                      SC  RF 1                                      VE
                                                                                                                                                                     IL1 7A                            ins
                                                                    Cl           Cr                                      2R BD                                   TN Fa
                                                                                                                      HE                                               lph a


   c Held-out targets and indexed motifs
                    HyDeNovo-1.0                                             RFD4-Proteina                                                BoltzGen                                  RFdiffusion3
                                            Protein interfaces                                              Ligands, strict                                                        Indexed motifs
                  60                                                                                                                                                  53.3
                                                                                                                                                                                    46.0



 Pass rate (%)
                                                                                               43.3                                                                                                40.0
                  40      31.7
                                                                                                            27.8                                                                                                28.3
                  20
                                             18.6
                                                               6.1
                                                                             0.0                                                         0.8          0.6
                   0
                   n     180                  360             180            180                180          180                   120               174               300          300            300          300
                  Hit   17/30                15/30            4/30           0/30              26/30        23/30                  1/20              1/29             14/15        14/15          10/15        10/15

   d Monomer pass rates (%)                                                                                                                                                               Backbone RMSD ≤ 1.5 Å
                  Residues                                    100             150             250           400                           500            600             700          800                      Mean
                    HyDeNovo-1.0                              91.7           95.8             66.7          54.2                         66.7           79.2           54.2           54.2                    70.3%

                    RFD4-Proteina                             87.5           75.0             75.0          72.5                         65.0           72.5           33.3           4.2                     60.6%

                    BoltzGen                                  66.7           50.0             33.3          33.3                          4.2            0.0             0.0          0.0                     23.4%

                    RFdiffusion3                              62.5           37.5             0.0               0.0                       0.0            0.0             0.0          0.0                     12.5%

                                                                                                            0                                                     100%

Figure 3: Design performance across molecular tasks and individual protein targets. a, Left, pass rates for
methods in the public comparisons in Table A4 at 200 attempts per target. Ligand coordinates were unﬁxed for all
pocket results shown here except Proteina-Complexa. Asterisks mark search or optimization. Dashes indicate
unreported results. Right, differences from RFD4-Proteina High in percentage points (pp), calculated before
rounding. Error bars show pointwise 95% paired bootstrap intervals. Bold P values are below 0.05 after Holm
correction across 19 comparisons. b, Protein–protein interaction (PPI) pass rates for backbone (BB) and all-atom
(AA) target inputs. The rows share the target order in Table A77. Fractions at left show target coverage for each
method. c, Proteins and ligands held out of preference training and indexed motifs. Hit gives the number of
targets with a pass relative to the number tested (Table 4). d, Each length contributes equally to the mean. At 800
residues, 13 of 24 HyDeNovo-1.0 designs passed (95% Wilson interval, 35.1–72.1%, Tables A14 and A15).




                                                                                                                  8

## Page 9

HyDeNovo-1.0 Technical Report                                                                                                                                                                Hyra Team


    a Protein interfaces, binder backbone RMSD                                                                                                        24 targets, 200 designs per target and input

                                                        Backbone input                                                                                       All-atom input
                     40                                                                                                         40
                             32.0
                                           28.1                                                                                          29.2



 Pass rate (%)                                                                                              Pass rate (%)
                     30                                                                                                         30

                                                          19.3
                     20                                                  17.0                                                   20                 16.9
                                                                                      13.7
                                                                                                     8.9                                                      9.9
                     10                                                                                                         10
                                                                                                                                                                         4.8        4.5         3.6
                      0                                                                                                          0
                           HyDeNovo                       RFD4-Proteina                                                                         RFD4-
                                                                                                                                      HyDeNovo Proteina                      Proteina
                              1.0                                                              ESMFold2                                  1.0            BindCraft* BoltzGen Complexa           RFD3
                                    Search*             High        Medium             Low                                                       High
                     Hit     24/24         22/24        22/24        21/24            21/24      15/24                          Hit      24/24    21/24      19/24      16/24      12/24       16/24

    b Ligand pockets and catalytic scaffolds                                                                                                                                   200 designs per target

                               Ligand pockets, unfixed coordinates (77 targets)                                                                   Catalytic motifs, M-CSA (37 targets)
                     80                                           Strict               DISCO                                    20                 18.7
                                   72.7
                                                   64.7                                                                                  15.0                14.7



 Pass rate (%)                                                                                              Pass rate (%)
                     60                                                                                                         15

                     40                     34.3                                                                                10                                       8.0
                            30.8                                   27.7                              31.3
                                                                                      25.9
                     20                                                                                                          5                                                  3.3
                                                            4.0                 3.6            2.6                                                                                              0.8
                      0                                                                                                          0
                           HyDeNovo           RFD4-                                                                                   HyDeNovo     RFD4-Proteina       AlphaP.
                              1.0            Proteina       BoltzGen             RFD3          DISCO                                     1.0                            novo       RFD3        RFD2
                                               High                                                                                            Search*       High
      Strict                 77/77            77/77              54/77           64/77          57/77                           Hit      36/37    35/37      35/37      31/37      22/37       13/37
    DISCO                    77/77            77/77              76/77           77/77          77/77

                     Ligand outcomes for HyDeNovo-1.0                                                                                                                                 15,400 designs


                       Strict only 252 (1.6%)                            Both 4,496 (29.2%)                                     DISCO only 6,706 (43.5%)               Neither 3,946 (25.6%)

    c Generation time and pass rate                                                                             d Variation across targets
                                          One shot                  Optimization                                                                             HyDeNovo-1.0

                                                           HyDeNovo-1.0 15.86 s                                                 100

                     30

                                                                                                                                75




 AF3 pass rate (%)
                                                                                                                Pass rate (%)
                     20
                                          RFD4-Proteina High 4.01 s
                                                                                                                                50
                                                                          BindCraft* 153.40 s
                     10                                             PXDesign 39.80 s
                            BoltzGen 3.41 s                                                                                     25

                                       RFdiffusion3 5.15 s
                           Complexa 3.25 s
                      0                                                                                                          0
                              3                    10                30                  100         200                                   PPI      PPI      Ligand    Catalytic    DNA        DNA
                                                                                                                                         BB input AA input    strict    motif      unfixed     fixed
                                     Generation time (GPU-seconds, log scale)
                               RFD4-Proteina Search* (backbone) 28.1% pass                                                           n     24        24        77         37         3          3
                                      62.69 s generation + 2.88 s AF3                                               Median                24.5      20.8      26.5       8.0        2.5        2.0

Figure 4: Pass rates, target coverage and generation time. a, BB and AA denote backbone and all-atom target
inputs. Both tests measure binder backbone RMSD. Hit gives the number of targets with at least one pass.
Asterisks denote search or optimization. b, All ﬁve methods used unﬁxed ligand coordinates for pocket design.
The strip shows how often the two tests agreed for HyDeNovo-1.0 (Table A47). M-CSA uses ﬁxed ligands and
records clashes separately. RFD2 and RFD3 denote RFdiffusion2 and RFdiffusion3. AlphaP. novo denotes
AlphaProtein-novo. c, Times for all-atom protein inputs exclude AF3 refolding. Values are means for
HyDeNovo-1.0, batch averages for RFD4-Proteina High and medians for PXDesign. Sample sizes and computing
environments differed (Supplementary Section N.2 and Tables A6 and A7). Backbone search costs are shown
separately. d, Each point represents one target under the indicated condition (200 designs). Horizontal lines show
medians across n targets under the criteria in Table 2. Table A47 uses the local criteria.




                                                                                                            9

## Page 10

HyDeNovo-1.0 Technical Report                                                                                            Hyra Team


Table 2: Pass rates and target coverage at 200 attempts per target condition. Each cell gives the pass rate (%)
above the fraction of targets with at least one passing design.

                                            Protein input                   Ligand criterion                   Other tasks

Method                                 Backbone          All-atom             Strict         DISCO           M-CSA                DNA
One-shot generation with unﬁxed ligand coordinates for pocket design
                                     32.0           29.2          30.8                          72.7            15.0              3.0 U
HyDeNovo-1.0                        24/24         24/24         77/77                          77/77           36/37                3/3
                                             19.3             16.9             34.3             64.7            14.7              3.5 U
RFD4-Proteina High
                                            22/24            21/24            77/77            77/77           35/37                3/3
                                             17.0                              29.8             60.9            12.3              3.0 U
RFD4-Proteina Medium                                             —
                                            21/24                             77/77            77/77           35/37                3/3
                                             13.7                              29.0             62.0            12.1              2.8 U
RFD4-Proteina Low                                                —
                                            21/24                             77/77            77/77           32/37                3/3
                                                               4.8              4.0             27.7                              0.8 F
BoltzGen                                        —                                                                  —
                                                             16/24            54/77            76/77                                2/3
                                                               3.6              3.6             25.9             3.3              0.8 F
RFdiffusion3                                    —
                                                             16/24            64/77            77/77           22/37                2/3
                                                                                                                 8.0
AlphaProtein-novo                               —                —                —               —                                    —
                                                                                                               31/37
AlphaProtein-novo                                                                                                7.4
                                                —                —                —               —                                    —
+ LigandMPNN                                                                                                   30/37
                                                                                2.6             31.3
DISCO                                           —                —                                                 —                   —
                                                                              57/77            77/77
                                              8.9
ESMFold2                                                         —                —               —                —                   —
                                            15/24
                                                               2.6
RFdiffusion                                     —                                 —               —                —                   —
                                                             16/24
                                                                                                                 0.8
RFdiffusion2                                    —                —                —               —                                    —
                                                                                                               13/37
                                                                0.7
Genie3                                          —                                 —               —                —                   —
                                                               8/24
One-shot generation with ﬁxed ligand coordinates for pocket design
                                                                  15.9                          45.3                              2.2 F
RFD4-Proteina High (ﬁxed)               —              —                                                           —
                                                                 72/77                         77/77                                3/3
                                                      4.5          0.1                          14.8             3.3
Proteina-Complexa                       —                                                                                              —
                                                   12/24         11/77                         62/77           22/37
                                                      1.5          0.1                           1.6             0.9              0.0 F
ODesign                                 —
                                                   13/24          6/77                         51/77            4/37                0/3
Search and optimization
                                             28.1                              46.6             76.4            18.7              4.8 U
RFD4-Proteina Search*                                            —
                                            22/24                             77/77            77/77           35/37                3/3
                                                               9.9
BindCraft*                                      —                                 —               —                —                   —
                                                             19/24
                                                               7.2
BindCraft2*                                     —                                 —               —                —                   —
                                                             18/24
                                                               6.9              0.8              4.0                              0.3 U
Protein-Hunter*                                 —                                                                  —
                                                             21/24            40/77            63/77                                1/3
Sampling. Each target condition contributes 200 attempts, including failures. The HyDeNovo-1.0 row covers 33,600 attempts. The
benchmark CSV gives counts for HyDeNovo-1.0 and RFD4-Proteina High. Public results use the RFD4-Proteina manuscript data of 21
October 2026 (Corley et al., 2026). An asterisk marks search or optimization. Computational costs varied at the same sampling depth.
Protein inputs. Both input types covered the same 24 proteins (4,800 attempts each). For backbone and all-atom inputs alike, the test
measures binder backbone RMSD after alignment of the target backbones. Table A77 gives counts by target.
Ligand inputs. Both settings specify ligand identity. In the unﬁxed setting used by HyDeNovo-1.0, the model determines the ligand
coordinates. In the ﬁxed setting, the supplied coordinates remain constant during generation. These settings apply to pocket design.
We applied the strict and DISCO tests to the same designs (Appendix O).
Other tasks. The M-CSA column uses fully ﬁxed ligands and treats clashes as diagnostic. F and U denote ﬁxed and unﬁxed DNA.
With ﬁxed DNA, 12/600 HyDeNovo-1.0 attempts passed (2.0%, three of three targets). Dashes indicate unreported conditions.
Table A73 lists additional settings.
Uncertainty and diversity. Table A4 gives paired conﬁdence intervals. Tables A75–A78 detail the scoring criteria and individual
results. Tables A2, A6 and A76 report cluster yields.




                                                                 10

## Page 11

HyDeNovo-1.0 Technical Report                                                                 Hyra Team



3.2   Generalization to recent targets and longer chains

We tested generalization on two panels with different degrees of overlap with training data. Each com-
prised 60 targets (30 proteins and 30 small molecules).

Targets held out of preference alignment. We ﬁrst examined targets encountered during pretraining
but excluded from preference alignment. Target sets and sampling depths differed across methods, so
these comparisons are descriptive (Table 4). For protein interfaces, 57 of 180 HyDeNovo-1.0 designs
passed (31.7%). The corresponding rates were 18.6% for RFD4-Proteina, 6.1% for BoltzGen and 0.0% for
RFdiffusion3 (Fig. 3c). For ligand pockets, the strict and DISCO pass rates were 43.3% and 83.9%. The
151 DISCO passes occupied 136 clusters of generated chains and 128 of AF3 refolds (Table A18).

Targets released from February 2025 onwards. We ﬁltered protein targets by sequence identity and
ligands by chemical similarity to training data. The ligand ﬁlter did not apply to the accompanying
proteins, so related folds could occur in both sets (Table A16). At six attempts per target, HyDeNovo-1.0
covered 20 of 30 protein targets under each RMSD criterion. Pass rates were 45.6% for binder backbone
atoms and 44.4% for all binder atoms. The strict ligand test gave passes on 20 of 30 targets (28.3% of
attempts) and DISCO on 27 of 30 (76.1% of attempts, Tables 3 and 10).

Sensitivity to scoring. All methods received the same target backbones. We used binder backbone
RMSD as the primary measure because one BoltzGen-1 output lacked usable side chains. Pass rates
were 45.6% for HyDeNovo-1.0, 19.4% for RFD4-Proteina Medium, 10.6% for BoltzGen-1 and 6.7% for
PXDesign, the latter two with SolMPNN (Table 3). For HyDeNovo-1.0, 51 of 84 designs passed on
targets with continuous residue numbering and 31 of 96 on targets with gaps after cropping (Fig. 5c).
The choice of predictor affected these estimates. For HyDeNovo-1.0, 56.7% of designs passed with
Protenix-mini using receptor templates. Under ESMFold2.1, 32.8% met both the conﬁdence and ge-
ometry thresholds. In single-sequence mode, Mol-1-base (Molence-Bio, 2026) and Protenix-v1.0.0 gave
much lower rates (2.2% and 3.3%, Table A57).
For ligand pockets, the strict AF3 pass rate was 28.3% for HyDeNovo-1.0, 22.2% for RFD4-Proteina
Medium and 1.1% for BoltzGen-1. DISCO gave 76.1%, 62.8% and 22.8%, respectively. Three ligands
absent from the AF3 dictionary for HyDeNovo-1.0 counted as failures. The other methods used custom
entries. Across four other predictors, HyDeNovo-1.0 pass rates ranged from 50.6% with ESMFold2.1 to
83.9% with Boltz-2. Mol-1-base returned 176 scores, with 125 passes across all 180 attempts.

Monomer length. Across eight equally weighted lengths from 100 to 800 residues, local AF3 pass rates
averaged 70.3% for HyDeNovo-1.0, 60.6% for RFD4-Proteina, 23.4% for BoltzGen and 12.5% for RFdif-
fusion3 (Fig. 3d). The difference between the two highest means was inconclusive (pHolm = 0.6343).
For HyDeNovo-1.0, each passing monomer from 250 to 800 residues formed a separate cluster within
its length group. At 800 residues, 13 of 24 HyDeNovo-1.0 designs passed (54.2%, 95% Wilson interval,
35.1–72.1%), compared with one of 24 RFD4-Proteina designs (Tables A14 and A15).
In a separate Boltz-2 analysis, all eight 800-residue monomers generated without MPT were predomi-
nantly helical. The ﬁve that passed were more compact and less repetitive on average than the three that
failed (Table A50). Boltz-2 assessments of longer chains used length-speciﬁc criteria (Fig. 6b).

Local geometric constraints. In local tests, HyDeNovo-1.0 recovered motifs more often than RFD4-
Proteina whether or not we speciﬁed residue indices. Neither difference was signiﬁcant after grouping
conditions by structure and adjusting for multiple comparisons (Table A4). Across 40 antigen–scaffold
pairs, no nanobody design met the strict joint criterion for all three complementarity-determining re-
gions (CDRs). Appendix D gives the thresholds.




                                                   11

## Page 12

HyDeNovo-1.0 Technical Report                                                                                                                                                                    Hyra Team


   a Protein interfaces on recent targets                                                                                                                             30 targets, six designs per target
                          AF3, backbone                             AF3, all atoms                         Protenix-mini, template                                              ESMFold2.1

                  60                 56.7

                         45.6 44.4



  Pass rate (%)
                                                   43.3 42.2 43.9
                  40
                                            32.8                     32.2

                                                                            19.4 18.9
                  20                                                                    15.0
                                                                                               10.6 10.6                    12.2                     10.0
                                                                                                                                   8.9     6.7 6.1          5.6
                                                                                                           0.0                                                      0.0 0.0 0.0 0.0      0.0 0.0 0.0 0.0
                   0
                          HyDeNovo-1.0                 No MPT                RFD4-Proteina               BoltzGen-1*                             PXDesign               Promera              OpenDDE-v2‡
                                                                               Medium                                                             (0.1.0)               (2606)†
                   BB           82/180                  78/180                     35/180                   19/180                                12/180                 0/180                  0/180
                   AA           80/180                  76/180                     34/180                       0/180                             11/180                 0/180                  0/180
                   Hit          20/30                    20/30                      17/30                          8/30                            8/30                   0/30                   0/30

   b Ligand pockets on recent targets                                                                                                                                 30 targets, six designs per target
                          HyDeNovo-1.0                                  No MPT                                              RFD4-Proteina Medium                                 BoltzGen-1
                  100
                                                                                     83.9 86.1                                                                                        82.8
                  80                                   76.1                                       75.0                                                                                       78.3
                                                              71.7                                                                                          69.4 67.2



  Pass rate (%)
                                                                     62.8                                63.9                       63.9                                                            62.2
                  60                                                                                                         50.6
                                                                                                                                           46.1                         44.4
                  40
                         28.3
                                22.2 22.2                                   22.8                                                                                                                           22.2
                  20                                                                                                                              15.0
                                                                                                                                                                               10.6
                                              1.1
                   0
                                  AF3                          AF3                                                                                                                            Protenix
                                                                                            Boltz-2                                ESMFold2.1                     Mol-1-base
                                  strict                      DISCO                                                                                                                            v1.0.0

                                  20/30                        27/30                           30/30                                     28/30                      29/30                      30/30
                                  18/30                        26/30                           30/30                                     29/30                      29/30                      30/30
       Hit
                                  21/30                        29/30                           30/30                                     27/30                      28/30                      29/30
                                  2/30                         20/30                           26/30                                     9/30                       8/30                       13/30

   c Protein interfaces by chain continuity after cropping
                          Continuous, 14 targets                                                                                     Chain breaks, 16 targets

                           60.7              59.5
                  60                                                                                                         60




 Pass rate (%)                                                                                              Pass rate (%)
                  40                                                                                                         40
                                                                                                                                         32.3
                                                                                                                                                         29.2
                                                           21.4              20.2
                  20                                                                                                         20                                       17.7
                                                                                               10.7
                                                                                                                                                                                      2.1            3.1
                   0                                                                                                          0
                         HyDeNovo                         RFD4-                          PXDesign                                  HyDeNovo                           RFD4-                      PXDesign
                            1.0             No MPT       Proteina       BoltzGen-1*
                                                                                          (0.1.0)                                     1.0            No MPT          Proteina     BoltzGen-1*
                                                                                                                                                                                                  (0.1.0)
                                                         Medium                                                                                                      Medium
                           51/84            50/84          18/84            17/84              9/84                                  31/96           28/96            17/96           2/96           3/96

Figure 5: Sensitivity to scoring on targets released from February 2025 onwards. No MPT denotes omission of
multimodal preference training. Each rate includes all 180 attempts per method and task (Table 3). a, AF3 scoring
includes backbone (BB) or all binder atoms (AA). Hit denotes the number of targets with a backbone pass.
Protenix-mini used templates (v0.5.0). ∗ One ﬁle lacked usable side chains. † Single sequence. ‡ No template. b, Hit
gives the number of targets with a pass under each criterion. For both HyDeNovo-1.0 and No MPT, 161 of 180
ligand attempts had eligible AF3 scores. Both AF3 tests count unscored attempts as failures. The strict test gave 51
and 40 passes, respectively (Table 10). Other predictors require ipTM ≥ 0.8 and RMSD ≤ 2 Å after alignment on
the binder (Boltz-2) or target (others). c, AF3 backbone pass rates by chain continuity before renumbering for
BoltzGen-1. Promera and OpenDDE-v2 had no passes in either subset.




                                                                                                         12

## Page 13

HyDeNovo-1.0 Technical Report                                                                                                                                                                              Hyra Team


  a Targets held out of preference training                                                                                                                                           30 proteins and 30 ligands
                                  Pass rate (strict for ligands)                  Cluster yield (strict for ligands)                              DISCO pass rate                      DISCO cluster yield
                                                                    Protein interfaces                                                                                              Ligands
                 40                                                                                                                              100

                 30                                                                                                                               75


 Rate (%)
                 20                                                                                                                               50

                 10                                                                                                                               25
                                                                    —             —                        —                                                                         —
                         0                                                                                                                            0
                                HyDeNovo RFD4 BindCraft Proteina BoltzGen PXDesign                                  RFD3‡                                   HyDeNovo RFD4     Proteina
                                   1.0   Proteina       Complexa                                                                                               1.0  Proteina Complexa BoltzGen                  RFD3‡

                                      31.7        18.6         7.5           7.2            6.1       5.6            0.0                                      43.3        27.8       0.6           0.8           0.6
                                      30.6        16.9         —             —              2.8       —              0.0                                      41.1        24.4        —            0.8           0.6
                                                                                                                                                              83.9        63.3       16.0          8.3           16.1
                                                                                                                                                              75.6          —         —             —             —
                     n             180             360         67            180            180      180             180                               n       180         180       162           120           174
                    Hit           17/30           15/30       5/25           6/30           4/30     5/30            0/30                             Hit     26/30       23/30       —            1/20          1/29
  b Monomer pass rates and cluster counts by length                                                                                                                                    Backbone RMSD ≤ 1.5 Å
                                        This study                                    RFD4-Proteina                                             BoltzGen                               RFdiffusion3‡
                                                            HyDeNovo-1.0                                                                                                      No MPT
                                100                                                                                                       100




            AF3 pass rate (%)                                                                                         AF3 pass rate (%)
                                75                                                                                                         75

                                50                                                                                                         50

                                25                                                                                                         25

                  0                                                                                                        0
            Length 100 150                         250          400        500        600     700   800              Length 100 150                            250            400    500      600         700     800
        Passes 22 23                                16          13          16        19       13     13            Passes 23 23                                21            17     16       16          19          14
     Clusters 10 15                                 16          13          16        19       13     13            Clusters 12 16                              20            17     16       16          19          14
                                                         Chain length (residues)                                                                                      Chain length (residues)
  c Motif placement and computational cost
                                                  Atomic motifs (15 conditions)                                                                             Generation without MPT (60 flow steps)
                                      Pass rate                         Cluster yield
                                                                                                                                          200                                                              191.4
                                                    Indexed                                   Unindexed


                                                                                                                     s per design
                 60
                                                                                                                                          100
                 40

 Rate (%)
                                                                                                                                           0
                 20
                                                                                                                                                                                                               22.3
                                                                                                                                          20
                         0

                                                                                                                     Peak GiB
                                HyDeNovo RFD4 BoltzGen                    RFD3          HyDeNovo RFD4
                                   1.0  Proteina                                           1.0  Proteina                                  10
                                      53.3        46.0       40.0         28.3              44.4     36.0
                                      18.7        16.0       6.7           8.7              31.7     18.0                                  0
                           n          300         300        300           300               180      300                                       100          250        400         600             800           1,000
                  Hit             14/15       14/15         10/15         10/15             14/15   14/15                                                              Chain length (residues)

Figure 6: Local evaluations of interfaces, monomers and motif placement. a, Targets were seen in pretraining
and held out of preference training. Hit denotes targets with a pass among those evaluated. For ligands, Hit uses
the strict criterion. DISCO cluster yields were available only for HyDeNovo-1.0. n counts designs. Dashes denote
missing results. Proteina-Complexa evaluated 27 ligands and RFdiffusion3 evaluated 29. Clustering conventions
vary across methods. ‡ Local RFdiffusion3 (RFD3) runs used one sequence per backbone for holdouts and
monomers (Tables 4 and A14). b, Blue curves show AF3 pass rates for HyDeNovo-1.0 (left) and No MPT (right) at
backbone RMSD ≤ 1.5 Å (24 designs per length, 95% Wilson intervals). Counts below each plot give passes and
clusters of passing AF3 refolds for the blue series. Both plots share the same three references. In longer chains
without MPT, Boltz-2 gave RMSD ≤ 2 Å for 5 of 16 at 1,000 residues and scTM ≥ 0.8 for 4 of 4 at 1,200 residues. c,
Motif tests covered 15 conditions from 12 structures. Time and peak memory were measured on one device over
60 steps without MPT.




                                                                                                               13

## Page 14

HyDeNovo-1.0 Technical Report                                                                     Hyra Team



3.3   Structural diversity and recognition of molecular partners

Selection and secondary structure. At 200 attempts per target and input, every protein target yielded a
local pass, yet four targets accounted for over a third of passes for each input (Table A47). Helical binders
were overrepresented among passes. We deﬁned this group by the fractions of residues in helices (H)
and sheets (E), requiring H ≥ 50% and E < 5%. Before screening, 3,834 of 4,800 designs with backbone
input (79.9%) and 3,866 of 4,800 with all-atom input (80.5%) fell outside this group. Among passing
designs, these proportions fell to 66.1% and 63.9%, respectively. The matched ablation in Section 4.4
uses a separate fold classiﬁcation.

Binder structure and interface conﬁdence. To assess partner recognition, we examined a panel of 285
HyDeNovo-1.0 designs that passed the local AF3 screen and 24 mismatched protein pairs (Table 5). For
both community protein inputs, three other predictors reproduced binder folds with median backbone
RMSD below 1 Å. For backbone inputs, median Protenix-mini interface conﬁdence (ipTM) was 0.149 by
default and 0.804 with a template. For mismatched pairs, the corresponding medians were 0.130 and
0.149. The conﬁgurations differed in both weights and receptor input.
Across 46 ligand pairs matched by molecular mass, Boltz-2 interface conﬁdence distinguished intended
partners from decoys with an area under the receiver operating characteristic curve (AUROC) of 0.888.
Predicted binding probability and potency gave AUROCs of 0.784 and 0.700, respectively. These AU-
ROCs describe the selected pairs.

Ligand geometry. Across 36 M-CSA complexes, 28 generated structures and 24 AF3 refolds passed all
PoseBusters checks (Table 5). The generated and refolded structures agreed on stereochemistry for 14 of
31 chiral ligands.

Structural similarity. In 65.7% of 321 PDB40 searches with Foldseek 3Di+AA, the closest match had
a query-normalized TM-score below 0.5. The median score was 0.452 and median sequence identity
was 15.0% (Table A72). Inferences about fold novelty depend on database coverage and the alignment
method. Supplementary Section N.2 compares alignment methods on designs generated without MPT.

3.4   Agreement among predictors varies with receptor geometry

We tested a separate panel of 276 AF3-passing designs generated without MPT and 23 mismatched
protein pairs. Five of six additional predictors had no role in preference scoring. The sixth, Protenix-
v1.0.0, belongs to a family used in scoring (Table 6).
All ﬁve additional predictors capable of assessing small molecules assigned high median ipTM to ligand
complexes. Scores varied more for duplex DNA and protein interfaces. ESMFold2.1 (Biohub ESM Team,
2026) assigned high conﬁdence across all three protein interface cohorts without alignments or tem-
plates. SimpleFold2-3B (Apple Machine Learning Research, 2026) gave lower scores despite recovering
the binder folds.

Receptor geometry. Without alignments or templates, four predictors that usually rely on multiple se-
quence alignments (MSAs) showed large deviations in receptor geometry and low interface conﬁdence.
The Protenix-mini variant with a template reproduced receptor geometry more closely and assigned
higher conﬁdence to intended complexes, with little change for mismatched pairs (Fig. 7c).

Partner discrimination. ESMFold2.1 distinguished intended protein partners from decoys with an AU-
ROC of 0.902. In 43 ligand pairs matched by molecular-weight rank, Boltz-2 interface conﬁdence again
gave a higher AUROC than the binary binding score. Predicted potency showed little discrimination
(AUROC 0.535, one-sided paired Wilcoxon p = 0.431). Of the three Boltz-2 scores, only interface conﬁ-
dence contributed to preference training (Table A56).




                                                     14

## Page 15

HyDeNovo-1.0 Technical Report                                                                                                                           Hyra Team



 a Predicted interface confidence
  Preference scoring             Not used                        Other version used                                Model or family used

                                               Protein interfaces                                     Ligands                      Duplex DNA
                                    Backbone        All-atom        Temporal          SM-77                 Temporal             Fixed        Unfixed       ipTM
                                                                                                                                                               1.0
    ESMFold2.1                         0.881         0.862            0.925           0.843                      0.960           0.641         0.816
    SimpleFold2-3B                     0.487         0.377            0.533           0.805                      0.893           0.302         0.596
                                                                                                                                                                  0.8
    Mol-1-base                         0.241         0.265            0.201           0.907                      0.980           0.847         0.838
    OpenDDE-v2                         0.186         0.149            0.153           0.886                      0.940           0.956         0.920
    Promera (2606)                     0.182         0.172            0.218               —                        —             0.937         0.888              0.6

    Protenix-v1.0.0                    0.225         0.257            0.237           0.955                      0.973           0.905         0.865

    Protenix-mini, template                                                                                                                                       0.4
                                       0.868         0.824            0.934               —                        —              —              —
    Protenix-mini, default             0.142         0.158            0.161               —                        —              —              —
    AF2-IG, single chain               0.821         0.811            0.880               —                        —              —              —                0.2

    Boltz-2 confidence                 0.492         0.492            0.244           0.917                      0.961           0.950         0.965
    Protenix v0.5.0 base               0.136         0.172            0.166           0.899                      0.965           0.914         0.925              0.0


 b Discrimination of cognate pairs and decoys                                         c Receptor geometry and confidence
     AUROC               AUPRC                    Chance (AUROC)                                     Protein interfaces, backbone input
  Protein pairs                                                  AUROC AUPRC                          1.0
   ESMFold2.1                                                      0.902   0.930                                       ESMFold2.1

   Protenix-mini, tmpl                                             0.873   0.911                                                         Protenix-mini variants
                                                                                                      0.8
   AF2-IG (17 pairs)                                               0.706   0.795                                                         Median ΔipTM +0.635
                                                                                                                Protenix-mini               46 paired designs
   Promera, iCS                                                    0.701   0.714                                with template



                                                                                       Median ipTM
                                                                                                      0.6
   Boltz-2 confidence                                              0.667   0.756
                                                                                                                         SimpleFold2-3B           Protenix-v1.0.0
   Mol-1-base                                                      0.626   0.703
   Promera, ipTM                                                   0.602   0.676                      0.4

   SimpleFold2-3B                                                  0.582   0.641                                                    Mol-1-base
                                                                                                                              OpenDDE-v2
   OpenDDE-v2                                                      0.573   0.660                      0.2
   Protenix v0.5.0                                                 0.552   0.579                                                         Promera
                                                                                                                                          Protenix-mini, default
   Protenix-v1.0.0                                                 0.533   0.530
                                                                                                      0.0
   Protenix-mini, default                                          0.439   0.467                            0             4              8         12              16
                                                                                                                       Median receptor self-RMSD (Å)
  Boltz-2 ligand scores (43 pairs)
                                                                                           Protenix-mini receptor self-RMSD (Å)
   Ligand ipTM                                                     0.812   0.819
                                                                                                                       Backbone All-atom Temporal         Decoy
   Binding probability                                             0.668   0.693
                                                                                           Template                       0.30        0.32      0.35       0.32
   −log   IC                                                       0.535   0.591
                                                                                           Default                       15.00      13.72      14.49      13.80
                             0      0.25    0.5    0.75      1

Figure 7: Interface conﬁdence and discrimination of mismatched partners without MPT. a, Median ipTM among
evaluable designs. The panel comprised 276 AF3 passes and 23 protein decoys. Sample sizes vary by predictor,
including 55–56 organic SM-77 ligands and 37–40 temporal ligands. Dashes denote unavailable scores. Symbols in
a–c identify predictors or scores by their role in preference training (Table 6). b, Areas under receiver operating
characteristic (AUROC) and precision–recall (AUPRC) curves for 23 protein pairs (17 single-chain pairs for
AF2-IG) and 43 ligand pairs matched by molecular-weight rank. c, Median receptor self-RMSD and ipTM. The
arrow links Protenix-mini variants that differ in both weights and template input. The median paired change in
ipTM uses 46 designs (Table A56).




                                                                           15

## Page 16

HyDeNovo-1.0 Technical Report                                                                   Hyra Team



4 Physical ﬁdelity, diversity and candidate selection

Close agreement between a design and its predicted structure can coexist with local clashes. A high
pass rate can also reﬂect repeated sampling of similar folds. We therefore examined atomic geometry
and fold composition alongside pass rates, distinguishing the effects of training from those of ranking
several designs for the same target (Fig. 8b,c).

4.1   Chain breaks and steric clashes after extended preference alignment

To assess geometry before heavy-atom relaxation, we used HyFF-andante, a learned interatomic poten-
tial in the OMol25 domain (Levine et al., 2025), to estimate energies and forces with heavy atoms ﬁxed
at their designed positions. We calculated the 95th percentile of heavy-atom forces for each protein com-
plex and report the median across complexes. Complementary measures included sequence plausibility
under HyInv-2.0-Pro and HyPLM-MoE-3B (Hyra Team, 2026a;b) and functional annotation by a ﬁxed
classiﬁer on a PDB panel.
Under standard alignment, the median predicted protein–ligand interaction energy remained negative
and functional classiﬁcation scores changed little. The extended schedule produced chain breaks and
steric clashes. Relative to standard alignment, median interaction energy became positive and the force
estimate for protein interfaces rose by a factor of 4,802 (Table 7). Both measures of sequence plausibility
and the functional classiﬁcation scores deteriorated (Fig. 9a). The schedules differed in four settings
besides duration, so these results apply to the schedules as a whole (Appendix E).

4.2   Effects of preference alignment and decoder calibration

A matched comparison separated changes in the generator from those in the decoder. We paired the
standard and calibrated decoders with three alignment conditions (none, short and standard), holding
sample counts and random seeds ﬁxed. With the standard decoder, the fraction of protein interfaces
passing AF3 evaluation rose from 14.6% without alignment to 31.3% after standard alignment. Both
ligand pass rates increased with either decoder (Table A27).
The effect of calibration depended on the evaluation. After standard alignment, calibration left ligand
pass counts unchanged and reduced the number of passing interfaces from 15 to 13 out of 48. In a
separate test, more interfaces met the joint criterion of Boltz-2 and AlphaFold2 with an initial guess
(AF2-IG) (Passaro et al., 2025; Jumper et al., 2021) after calibration, although the conﬁdence interval for
the difference included zero (Table 8).

Decoder efﬁciency. INT8 storage reduced the memory required for decoder parameters and buffers
from 488.90 to 124.54 MiB (74.53%). Every decoded sequence in the test matched its BF16 counterpart.
Compiled INT8 decoding was faster than eager BF16 and simulated quantization, but compiled BF16
had the lowest latency (Fig. 8a). Decoding accounted for only a small fraction of total generation time
(Supplementary Section N.3).




                                                    16

## Page 17

HyDeNovo-1.0 Technical Report                                                                    Hyra Team



4.3   Pass rates before and after ranking six designs per target

The temporal holdout allowed us to compare the pass rate across all six designs per target with the
pass rate of a single design chosen from the six. For each of 30 protein and 30 ligand targets, reciprocal
rank fusion (RRF) combined two predictor rankings. In the best-of-six comparison, AF3 evaluated the
top-ranked design without contributing to the ranking (Table 9).
For protein interfaces, 44.4% of individual designs passed the all-atom test, compared with 60.0% of the
top-ranked designs (18 of 30). For ligand pockets, the strict pass rate rose from 28.3% to 50.0% (15 of 30).
Ranking with Protenix-mini and receptor templates alone gave the same result for proteins. Protenix-
v1.0.0 alone matched the combined ranking for ligands.
On a smaller set of protein interfaces, combining rankings gave the highest pass rate at K = 16 when
the same two predictors ranked and evaluated the designs. With a different predictor for evaluation,
adding sequence and energy scores could reduce the pass rate. Screening for physical plausibility before
ranking gave the same pass rate as ranking by structure alone (Fig. 9c and Tables A28 and A29).

4.4   Multimodal preference training shifts fold composition

Across the community benchmark, MPT had different effects on ligand pockets and catalytic scaffolds.
In unranked samples with the same architecture, decoder and numerical criteria, MPT increased the
DISCO pass rate by 4.1 percentage points and reduced the M-CSA pass rate by 2.1 points. Both changes
remained signiﬁcant after correction for ﬁve comparisons. For each protein input format, coverage
increased by one target and the interval for the change in mean pass rate spanned zero (Table A79).

Fold composition. In a separate analysis of fold composition, we matched 958 attempts per condition
by task and replicate (Table 10). We classiﬁed chains as all-α if H ≥ 35% and E < 5%, where H and E
are the fractions of residues in helices and sheets. Among 192 monomers per group (100–800 residues),
MPT reduced the all-α fraction from 77.1% to 48.4%. The number of designs outside this class more than
doubled, from 44 to 99. The number passing rose from 39 to 66, although the fraction passing within this
group fell. Across all monomers, the number of passes fell from 149 to 135 (Table A71) while median
backbone RMSD decreased from 0.622 to 0.383 Å.
The all-α fraction also fell in both binding tasks on the temporal holdout. Among 180 ligand designs per
group, the number meeting the strict criterion rose from 40 to 51 overall and from 3 to 23 outside the
all-α class. Of 180 protein designs per group, 76 passed the all-atom test without MPT and 80 with MPT.
Median target-aligned RMSD fell from 2.11 to 1.71 Å.

Backbone recovery and interface placement. Of 160 nanobody designs per group, 15 met the back-
bone criterion with MPT and one without. The strict interface test required both target-aligned binder-
atom RMSD and minimum interface predicted aligned error (ipAE) to be at most 2 Å. Neither group had
a pass. Relaxing only the ipAE limit to 5 Å gave ﬁve passes with MPT and none without (Fig. 8d). In the
DNA comparison, 5 of 246 designs passed the strict screen in each group. Boltz-2 assigned higher scores
to cognate than to shufﬂed DNA in a subset of HyDeNovo-1.0 designs. The difference between cognate
and shufﬂed scores did not vary signiﬁcantly with MPT (p = 0.239). These scores describe predicted
sequence preferences (Supplementary Section N.3).




                                                    17

## Page 18

HyDeNovo-1.0 Technical Report                                                                                                                                                              Hyra Team



 a Bio-VA-VAE decoder latency                                                                         b Candidate selection on recent targets
                            W8A8 simulated                 INT8 eager                                                        Protein interfaces, all atoms
                            BF16 eager                     BF16 compiled
                                                                                                                             Ligand pockets, strict criterion
                            INT8 compiled            Batch size 4, then 2 at ≥800
                       40
                                                                                                                        60                                                                 60.0%
                                                                                   33.6
                       30




                                                                                                  AF3 pass rate (%)
                                                                                                                                                                                           50.0%



 Latency (ms)
                                                                                                                        45
                                                                                                                                 44.4%
                       20                                                          18.9

                                                                                   12.8                                 30
                       10                                                                                                        28.3%
                                                                                                                                                                                           22.2%
                                                                                                                                                                                           18.9%
                        0                                                                                               15
                            100 200          400     600          800         1,000                                          1           2          3                                6
                                         Chain length (residues)                                                                         Candidate pool size (K)

             INT8 storage                124.54 MiB (−74.5%)                                                          One draw                    RFD4-Proteina Medium (dotted)
             Agreement                   100% sequence, 0.0035–0.0115 Å RMSD                                          Best of six by RRF          18/30 protein and 15/30 ligand targets

 c Fold composition and single-design success                                                                                                       No MPT                    HyDeNovo-1.0

                      100                                                                                             100
                                                                            88.3
                                                                                                                                 77.6




                                                                                                 AF3 pass rate (%)
                               77.1




 All-α fraction (%)
                       75                                                                                              75                70.3
                                                   56.7                            60.0
                                      48.4
                       50                                                                                              50                                       42.2 44.4
                                                           26.7                                                                                                                              28.3
                       25                                                                                              25                                                            22.2


                        0                                                                                                0
                               Monomer               Protein                 Ligand                                              Monomer                         Protein                 Ligand
                               −28.6 pp             −30.0 pp                −28.3 pp                                              −7.3 pp                        +2.2 pp                 +6.1 pp

 d Nanobody (VHH) and duplex DNA diagnostics
    AF3 criterion                                                           Pass rate (%)    No MPT HyDeNovo Δn                                         DNA partner discrimination
                                                                                                                                                                                P = 0.239
                      Backbone RMSD ≤ 2 Å                                                                     1/160           15/160         +14
                                                                                                                                                                0.03
                      Strict                                                                                  0/160              0/160        0                                           +0.0248
                                taRMSD ≤ 2 Å and min ipAE ≤ 2 Å

 VHH                  Relaxed taRMSD ≤ 2 Å and min ipAE ≤ 5 Å                                                 0/160              5/160       +5                 0.02

                                                                                                                                                        ΔipTM
                      Relaxed taRMSD ≤ 5 Å and min ipAE ≤ 5 Å                                                 1/160              9/160       +8                            +0.0118
                                                                                                                                                                0.01
                      Chain-pair ipTM ≥ 50                                                                    7/160           17/160         +10

                      Min ipAE ≤ 1.5 Å                                                                        4/150           10/150         +6                 0.00
 DNA
                                                                                                                                                                           No MPT    HyDeNovo-1.0
                      taRMSD ≤ 3 Å                                                                            1/150              8/150       +7                            n = 37          n = 57
                                                                        0     4       8     12                                                                         P = 0.065         P = 0.00054


Figure 8: Decoder efﬁciency, candidate selection and fold composition. a, Compiled INT8 decoding took
0.44–0.73 times as long as eager BF16 and was 2.62–5.79 times faster than simulated W8A8 (Table A68). b, Best of
six denotes the highest-ranked design per target by reciprocal rank fusion (RRF). AF3 evaluated the selected
designs independently. Solid lines show HyDeNovo-1.0 at each pool size. Dotted lines show single-design rates
for RFD4-Proteina Medium (Table 9). c, All-α fractions (H ≥ 35% and E < 5%) and single-design pass rates for 192
monomers and 180 designs per temporal task in each group. Differences in percentage points (pp) use unrounded
counts. d, Bars show rates and entries give counts for nanobodies (VHH) and unﬁxed DNA. ∆n is the count for
HyDeNovo-1.0 minus that for No MPT. Two HyDeNovo-1.0 nanobodies lacked backbone scores. The chain-pair
and overall ipTM thresholds yielded 17 and 18 passes, respectively (0–100 scale). Including 96 ﬁxed designs, 5/246
DNA designs passed the strict test in each group. Boltz-2 ∆ipTM is the mean cognate minus shufﬂed score (0–1
scale). Tests use one-sided paired Wilcoxon within groups and two-sided Mann–Whitney between groups
(Tables 10, A20 and A71).




                                                                                            18

## Page 19

HyDeNovo-1.0 Technical Report                                                                                                                                       Hyra Team



 a Effects of preference alignment
  Updates                      Ligand interaction energy (kcal/mol)                                                        PPI force, 95th percentile (eV/Å)

  0 Before                                                               −95.47                                                                                            3.9411

  100                                                                   −142.76                                                                                            3.2206

  150                                                                    −85.42                                                                                            3.2431

  200 Standard                                                           −96.85                                                                                            3.3054

  250                                                                    −60.32                                                                                            3.3932

  300                                                                    −68.51                                                                                            3.6729

  1,000 Extended                                                          82.40                                                                                        15,871.22

                        −150   −100    −50        0        50    100                                     1            10        100          1,000   10,000

                                                         Functional annotation, F                        (n = 256)                                     Protein sequence

  Alignment                       GO MF           GO BP          GO CC              EC                            InterPro             All             NLL              PPL
  Before                          0.7691          0.7171         0.7755           0.8080                          0.8159              0.7346          1.1983           5.7057

  Standard                        0.7883          0.7388         0.7835           0.8281                          0.8219              0.7482          1.2554           4.8263

  Extended                        0.7396          0.6645         0.7239           0.7757                          0.7459              0.6532          1.9468           7.3820


 b Matched decoder comparison                                                     c Joint pass rate after ranking
             Standard decoder                Calibrated INT8                                                 Joint (RRF)                Boltz-2               AlphaFold2

                PPI pass (%)                          Ligand pass (%)
        40                                 100                                                               80
                                                       81.3                                                                                                             75.00
                           28.1                                 75.0
        30                                   75
                                                                                                                                                                        62.50




                                                                                   Joint pass rate (%)
        20      18.8                         50                                                              60
                                                                                                                                                                        56.63

        10                                   25
                                                                                                             40
        0                                    0
                6/32       9/32
                                                                                                                       28.63
              Energy (kcal/mol)                    DNA bRMSD (Å)                                             20
        0                                  0.6
                                                      0.466     0.459
                                                                                                             0
    −40                                    0.4                                                                    1             2             4        8          16
               −52.47                                                                                                          Candidates per target, K
    −80                                    0.2
                                                                                    Separate evaluation, physical filter (K = 16)
                         −96.85
   −120                                      0                                      Boltz-2 ranking, AlphaFold2 evaluation                                                 75.0%

  PPI difference +9.4 pp (95% CI −6.3 to 25.0)                                      AlphaFold2 ranking, Boltz-2 evaluation                                                 68.7%


Figure 9: Effects of preference alignment and decoder calibration. a, Median interaction energy and median
95th-percentile heavy-atom force (log scale) estimated with HyFF-andante before heavy-atom relaxation. The
latter rose 4,802-fold between standard and extended alignment. Other training settings also differed. Bold values
mark the highest functional Fmax and lowest protein negative log-likelihood (NLL) and perplexity (PPL). b, Paired
decoder comparison with ﬁxed generator and encoder outputs. The difference for 32 protein interface pairs uses a
bootstrap interval and a two-sided exact McNemar test (p = 0.4531). Ligand interaction energy changed by
−44.38 kcal/mol (Table 8). Table A27 reports the separate AF3 comparison. c, Consensus pass rates across 8
protein targets (mean ± s.d. over 500 subsamples per size). Reciprocal rank fusion (RRF) combines rankings from
both predictors. The two results below the plot use different predictors for selection and evaluation (Tables A26
and A28).




                                                                             19

## Page 20

HyDeNovo-1.0 Technical Report                                                                  Hyra Team



5 Functional annotation and binding-site prediction

In an intact complex, the position of a molecular partner reveals which residues are in contact. To assess
how much two ProDiT predictions depend on this information, we compared them before and after
partner removal. SiteHead estimates contact probabilities for individual residues, whereas FuncHead
pools residue features by attention to predict annotations for the whole protein.

5.1   SiteHead relies on proximity to the partner

For each intact complex, we removed the molecular partner computationally and kept all protein coor-
dinates ﬁxed. The protein therefore retained its bound conformation, which may preserve clues to the
location of the binding site. We evaluated protein interfaces, ligand pockets and nucleic-acid binding
sites, excluding the fourth SiteHead channel for metal and catalytic contacts.
We measured how well SiteHead ranked contacting residues above other residues using the area under
the receiver operating characteristic curve (AUROC). A score of 0.5 corresponds to chance. SiteHead de-
tected contacts almost perfectly in an internal panel of 256 intact PDB complexes (Tables A30 and A31).
This panel included homologues of pretraining examples. To assess generalization, we examined com-
plexes released after 2024 with less than 30% sequence identity to pretraining proteins. All methods
could process 240 of the 256 complexes (Table A32).
On these held-out complexes, a distance rule and SiteHead both reached near-perfect discrimination
with the partner present. When we placed a decoy partner elsewhere on the protein, the predicted
contacts followed it. Removing the partner reduced AUROC to 0.459 for protein interfaces and 0.582 for
ligand pockets. Nucleic-acid binding sites were easier to locate (AUROC 0.710).

Functional annotation. Global annotations were less sensitive to partner removal. We measured Fmax ,
the maximum harmonic mean of precision and recall across score thresholds. Pooled across 187 anno-
tated complexes and 5,120 classes, Fmax was 0.3896 with the partner present and 0.4075 after removal.
On this pooled measure, FuncHead without the partner outperformed retrieval with either protein lan-
guage model and the training-frequency baseline. The largest gain over the frequency baseline was for
InterPro terms. Foldseek retrieval against PDB100 scored higher (0.5496, Table 11). FuncHead scored
lower on held-out than on internal structures (Fig. 11a and Table A33).

5.2   Protein features retain information about binding sites

To test whether SiteHead overlooked information about the binding site, we compared linear classiﬁers
on the same frozen protein features from 240 complexes. The analysis used a different tie-breaking
rule for homodimers (Supplementary Section N.4). When tested without partners, a classiﬁer trained
on intact complexes achieved a macro-average AUROC of 0.6071. Removing partners during training
raised this to 0.7913, above the baseline using geometry and amino acid identity alone (Table 12).
With the same scoring rule, the original SiteHead achieved 0.5804. Training without partners and up-
dating the ﬁnal two model blocks raised the score to 0.8561. In this comparison, the difference between
linear classiﬁers accounted for 66.8% of this gain. Updating the blocks with partners present had little
effect (Fig. 10 and Table A65).




                                                    20

## Page 21

HyDeNovo-1.0 Technical Report                                                                                                              Hyra Team



 a Site prediction with the partner present, removed or replaced by a decoy                                                          240 complexes

                Training (%)                Macro AUROC                      Site AUROC after removal    Decoy              Paired change
  Head          Omit   Decoy       Intact     Removed         True¹           PPI     Ligand       NA    False¹                    95% CI
  Baseline         –      –        0.9998      0.5804         0.5624         0.456    0.577      0.708   0.8944                     —

  Linear           0      0        0.9999      0.6071         0.5916         0.472    0.614      0.736   0.8350                     —
  Linear FT      50       0        0.9996      0.7302         0.6892         0.676    0.682      0.833   0.7871                      +0.161
  Linear         50       0        0.9990      0.7563         0.7068         0.721    0.699      0.849   0.7551            +0.201
  Linear FT      50      25        0.9992      0.7459         0.7294         0.703    0.691      0.844   0.7246                     —
  Linear         50      25        0.9946      0.7761         0.7590         0.755    0.714      0.860   0.6462              +0.236
  Linear        100       0        0.6339      0.7913         0.7665         0.787    0.727      0.861   0.3247                  +0.259

  MLP            50      25        0.9978      0.8131         0.7959         0.835    0.731      0.873   0.6189                     +0.304
  MLP           100       0        0.6484      0.8198         0.7957         0.848    0.738      0.874   0.3407                     +0.312

  Tx2            50      25        0.9989      0.8144         0.8048         0.847    0.735      0.861   0.4380                      +0.323

  Unf2             0      0        0.9999      0.5854         0.5065         0.474    0.599      0.684   0.9285           +0.023
  Unf2           50       0        0.9998      0.8434         0.6682         0.884    0.760      0.886   0.8105                           +0.355
  Unf2           50      25        0.9987      0.8466         0.8588         0.887    0.763      0.890   0.4693                           +0.357
  Unf2          100       0        0.6493      0.8561         0.8295         0.892    0.781      0.895   0.2856                           +0.363


  ¹ With a decoy present, evaluated at the true site or the decoy surface (false).                                  0.0    0.1      0.2      0.3   0.4
  After partner removal        Chance 0.50     Geometry and amino acid identity 0.6776

 b AUROC gains without the partner                                                    c Initialization and evaluation panel
  Change                                 Macro AUROC                         Share    Linear head        Fine-tuned         New             Change

  Baseline                      0.5804                                                50%                  0.7302          0.7563           +0.0261
  Retraining                      +0.0267                                     9.7%    50% / 25%            0.7459          0.7761           +0.0302
  Partner removal                        +0.1842                             66.8%
                                                                                      Panel size            256              240            Change
  Nonlinear head                              +0.0285                        10.3%

  Two blocks updated                               +0.0363                   13.2%    Unf2 (100%)          0.8480          0.8561           +0.0081

                            0.6         0.7             0.8            0.9            Baseline             0.5782          0.5804           +0.0022
  Total gain +0.2757 (0.5804 to 0.8561)

Figure 10: Partner removal during training accounts for most of the gain in site prediction. a, AUROC for intact
complexes, proteins with the partner removed and complexes with a decoy. Protein coordinates remain ﬁxed.
Darker cells indicate higher AUROC. Lower values are preferable at the decoy surface. Green bars show 95%
bootstrap conﬁdence intervals for the mean paired change from baseline after partner removal (234 complexes).
Training percentages indicate partner removal and decoy use. Tx2 uses a two-layer Transformer head and Unf2
updates the ﬁnal two blocks (Table 12). b, Contributions to the gain in macro-average AUROC when evaluated
without the partner. c, AUROC after partner removal for ﬁne-tuning (FT) versus training from scratch (new) and
for the expanded (256) versus standard (240) panels.


Distinguishing binding sites from decoy surfaces. A separate 55 MB prediction branch used the
frozen generator features. On a panel of 170 held-out complexes, training this branch with partner
removal and decoys raised macro-average AUROC after partner removal from 0.548 to 0.828 and re-
tained near-perfect contact detection in intact complexes. The AUROC for detecting non-interacting
decoy surfaces fell from 0.921 to 0.511, close to chance. Ligand pockets remained the hardest sites to
locate (Table A69 and Supplementary Section N.4).




                                                                               21

## Page 22

HyDeNovo-1.0 Technical Report                                                                  Hyra Team



5.3   Functional prompts and annotation enrichment

We compared the model’s response to a functional prompt with the frequency of the requested annota-
tion among structurally similar proteins. We evaluated 288 designs spanning 12 Gene Ontology (GO)
and Enzyme Commission (EC) terms and three strengths of classiﬁer-free guidance (Ho and Salimans,
2022). This analysis and the structural examples below used the No MPT ablation.
Before decoding, the mean probability assigned to the requested term rose from 0.0316 at w = 0 to 0.0512
at w = 2.5, where w is the guidance weight. Responses varied by term. The median probability fell at
intermediate guidance and ended slightly below its initial value. Boltz-2 predicted similar foldability at
all three settings (Fig. 11b and Tables 13 and A35).
For an external measure of annotation enrichment, we searched for the requested term among the ten
closest structural matches returned by Foldseek with TM-align. The fraction of designs with at least one
annotated match was 20.8% at w = 0 and 14.6% at w = 2.5 (permutation p = 0.233, Table A34). The
mean score for the requested term increased, but we found no evidence of enrichment among structural
neighbours.

Contact maps of generated complexes. We re-encoded three generated complexes without a func-
tional prompt. With the partner present, SiteHead highlighted the helix in the DNA groove of 7N5U,
the protein interface of Der f 21 and the ligand pocket of IAI (Fig. 11c). FuncHead assigned its highest
scores for 7N5U to DNA binding and the homeodomain-like superfamily.

5.4   Local structure and placement in a complex

The 350-residue DNA binder in Fig. 12a illustrates why fold recovery and interface placement require
separate measurements. The predicted binder closely matched the designed fold (backbone RMSD
0.62 Å after alignment on the binder). Alignment on the duplex gave a larger deviation of 3.16 Å, re-
ﬂecting a difference in placement.
For the IAI and OQO ligand pockets, the designs closely matched the Protenix predictions. AF3 recov-
ered the active-site motif of the ribokinase scaffold, and the 1YCR scaffold retained the ﬁxed p53–MDM2
binding helix. Supplementary Section N.4 gives the corresponding structural measurements.

Molecular context. The two protein interfaces in Fig. 12a involve cropped targets, a domain of SpCas9
and part of the inﬂuenza H1 haemagglutinin trimer. The helical binders occupy these interfaces in the
models, but the full assemblies may restrict access. The ﬁgure also shows the M0630 metalloenzyme
scaffold and long monomers. Memory requirements during refolding limited the chain lengths we
could evaluate.




                                                   22

## Page 23

HyDeNovo-1.0 Technical Report                                                                                                                       Hyra Team



 a Functional annotation and site prediction                                              b Guidance and external evaluation
       Internal          Held out          Prior                F                                                Mean                   Median
  Class              n                                 Internal Held out   Prior                  0.06                          0.0506              0.0512




                                                                                    Probability
  GO MF           117                                  0.7883   0.5098     0.3192                 0.04     0.0316


  GO BP           77                                   0.7388   0.3971     0.2571                 0.02
                                                                                                           0.0234               0.0202              0.0228

                                                                                                    0
  GO CC           82                                   0.7835   0.5186     0.4715
                                                                                                         Boltz-2 RMSD ≤ 2 Å
                                                                                                           91/96                 92/96              91/96
  EC              56                                   0.8281   0.5213     0.3339                 100



                                                                                    Folded (%)
                                                                                                   95
                                                                                                            94.8                 95.8                94.8
  InterPro        85                                   0.8219   0.6943     0.0743
                                                                                                   90

                                                                                                   85
  All classes     187                                  0.7482   0.4075     0.2047
                                                                                                         Foldseek top-ten matches
                                                                                                              TM-align                  3Di + AA
                         0     0.25 0.5 0.75       1
                                                                                                   30
                                    F
                                                                                                          20.8


                                                                                    Match (%)
  SiteHead AUROC                        Protein        Ligand       Nucleic acid                   20
                                                                                                                                                   14.6
                                                                                                                               10.4
  Intact                                0.9999         0.9999         0.9997                       10
  Partner removed                       0.4593         0.5823         0.7099                                      0.0                 1.0                 0.0
                                                                                                    0
  Decoy, true site                      0.4499         0.6027         0.6408                                 0.0                  1.5                 2.5
  Decoy, decoy site                     0.9909         0.8682         0.8303                                            Guidance strength


 c Predicted contacts in intact complexes
           Protein interface (Der f 21)                             Ligand pocket (IAI)                                    DNA interface (7N5U)




  Site probability       Low                                          High                                FuncHead DNA-binding probability (7N5U) 99.03%


Figure 11: Functional annotation, guidance and contact maps without MPT. a, Functional Fmax on 256 internal
structures and 187 held-out annotated structures with partners removed (τ = 0). For each class, n counts
annotated structures in the held-out set. The prior uses training frequencies. SiteHead AUROC uses 240 held-out
complexes. Tie resolution differs for three homodimers in Fig. 10 (Tables A33, A32 and A65). b, Mean and median
probability of the requested term before decoding, predicted foldability (dark marks, with 95% Wilson intervals
shaded) and matching annotations among the ten closest Foldseek hits for 12 terms and 96 designs per guidance
strength. Permutation tests comparing 0 with 2.5 gave p = 0.233 for TM-align and p = 1.000 for 3Di + AA
(Tables 13 and A34). c, Residue contact probabilities after re-encoding intact complexes without functional
prompts. FuncHead supplies the separate DNA-binding score.




                                                                             23

## Page 24

HyDeNovo-1.0 Technical Report                                                                                                  Hyra Team



 a Large complexes and long monomers                           Designed chain       Protein partner       DNA      N                 C

     SpCas9 domain · 600 residues                  H1 trimer · 602 residues                           DNA binder · 350 residues




                ipTM 94.9                                      ipTM 95.4                                  ipTM 82.5
        Binder 380 · Target 220                        Binder 320 · Target 282                  bRMSD 0.62 Å · taRMSD 3.16 Å

     M0630 scaffold · 450 residues                Monomer · 1,000 residues                            Monomer · 1,200 residues




            scRMSD 1.55 Å                        scRMSD 1.19 Å · scTM 0.988                       scRMSD 2.48 Å · scTM 0.956

 b Folds, interfaces and constrained sites
       Monomer · 800 residues                     Protein interface · Der f 21                        Protein interface · BBF14




         Boltz-2 scRMSD 0.80 Å                            Boltz-2 ipTM 94.4                                Boltz-2 ipTM 91.6

          Duplex DNA · 7N5U                             Ribokinase · 1RK2                                Fixed motif · 1YCR




      Boltz-2 backbone RMSD 0.42 Å                     AF3 motif RMSD 0.35 Å                            p53–MDM2 binding helix


 c Small-molecule pockets                                                                         Whole protein and binding-site detail




          IAI   Protenix target-aligned RMSD 0.057 Å                          OQO     Protenix target-aligned RMSD 0.133 Å

Figure 12: Structural examples generated without multimodal preference training. a, Boltz-2 predictions for two
cropped protein targets, a DNA complex, the M0630 metalloenzyme scaffold and two long monomers. Interface
scores use a 0–100 scale. For the DNA complex, bRMSD and taRMSD measure binder deviation after alignment on
the binder and duplex, respectively. Monomers are coloured from the N to the C terminus. b, Individual folds,
protein and DNA interfaces, a catalytic site and a ﬁxed helix. The ribokinase design was one of two passes in 16
attempts. The main benchmark used 200 attempts on this target (Table A11). c, Each pocket is shown in its protein
and in close-up. Protenix scores use target alignment.




                                                                 24

## Page 25

HyDeNovo-1.0 Technical Report                                                                     Hyra Team



6 Discussion

HyDeNovo-1.0 uses the same residue representation to generate a protein from its length alone, ac-
commodate a molecular partner or preserve a catalytic motif. The results reveal a recurring distinction
between fold recovery and molecular recognition. A predicted structure can closely reproduce the de-
signed protein backbone while placing a partner in a different position or orientation.

6.1   Fold recovery and interface placement

For protein interfaces, the benchmark changes the information supplied about the target while holding
the scoring rule ﬁxed. HyDeNovo-1.0 covered all 24 targets with and without target side chains. Its
mean pass rate exceeded those of ﬁve other methods in paired comparisons with all-atom inputs (Ta-
ble A4). Performance still varied among proteins. With either input type, ﬁve targets yielded more
passes for RFD4-Proteina High.
A ligand can occupy the intended region of a pocket in several orientations. DISCO measures the po-
sition of the ligand centre and the shape of the protein backbone. The strict test assesses individual
ligand atoms and prediction conﬁdence. Of the 11,202 designs that passed DISCO, 6,706 did not meet
the strict criterion. Conversely, 252 designs passed the strict test alone. The two criteria therefore capture
overlapping aspects of pocket geometry.
The nanobody results separate backbone recovery from interface placement. MPT increased the num-
ber of designs meeting the backbone criterion, yet none met the strict joint requirements for interface
placement and conﬁdence. Few DNA designs passed even when the duplex coordinates were ﬁxed.

6.2   How training changes the distribution of designs

Both tokenizers represented each residue in 32 dimensions. All were active in the aligned tokenizer,
compared with 19 in the unaligned tokenizer. Despite slightly higher aggregate reconstruction error, the
aligned representation gave lower early losses for both backbone positions and residue vectors. Physical
quality also varied across preference training schedules. The extended schedule produced chain breaks
and steric clashes, defects that can escape detection when assessment relies on prediction scores alone.
Multimodal preference training raised the DISCO pass rate for ligand pockets and lowered the pass rate
for catalytic scaffolds. For monomers, it changed the kinds of structures that passed. The total number of
passes fell, but the number outside the all-α class rose from 39 to 66. The increase came from generating
more designs outside that class, even though a smaller fraction of them passed. At each tested length
from 250 to 800 residues, each passing HyDeNovo-1.0 monomer occupied a distinct structural cluster.
The cluster counts measure diversity within the sample. Comparisons with known structures address
the separate question of novelty (Section 3.3).

6.3   What the predictions reveal about function

In intact complexes, a distance rule located binding sites as accurately as SiteHead. Removing the part-
ner revealed how much information the classiﬁer could extract from the protein itself. Given the same
protein features, a classiﬁer trained without partners located sites more accurately than one trained on
intact complexes. The bound conformation itself may preserve clues to the site. Functional prompts in-
creased the mean score for the requested annotation, with no detectable enrichment among structurally
similar proteins.
Some predictors also contributed to training preferences, limiting their independence as evaluators. The
temporal comparison estimates performance across all 180 attempts per task, regardless of AF3 outcome
(Table 3). In the partner comparisons, we tested whether predictors could distinguish intended partners
from mismatched controls among designs that had passed AF3 screening (Tables 5 and 6). Binding,
selectivity and catalytic activity have yet to be measured for these designs.




                                                     25

## Page 26

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team



Detailed comparisons and ablations

Table 3: Performance on recent targets at matched sampling depth. Each method contributed 6 designs per target.
BB and AA refer to the binder atoms scored after target alignment. Table A57 gives the chain-break analysis,
results from additional predictors and AF3 calibration.

Protein interfaces                      AF3 BB              AF3 AA        PTX-m-tmpl             ESM2.1       ESM2.1               AF3
30 targets, N = 180                      (n, tgt)            (n, tgt)                (tgt)     ta≤2 (tgt)   ≥0.8 (tgt)    cont14 / cb16

HyDeNovo-1.0                     45.6% (82, 20)       44.4% (80, 20)        56.7% (26)        32.8% (16)    54.4% (25)    51/84 / 31/96
No MPT                           43.3% (78, 20)       42.2% (76, 20)        43.9% (23)        32.2% (19)    63.9% (27)    50/84 / 28/96
RFD4-Proteina Medium             19.4% (35, 17)       18.9% (34, 16)        15.0% (13)        10.6% (13)    24.4% (18)    18/84 / 17/96
BoltzGen-1 + SolMPNN∗              10.6% (19, 8)         0.0% (0, 0)         12.2% (9)           8.9% (7)   19.4% (11)     17/84 / 2/96
PXDesign (0.1.0) + SolMPNN          6.7% (12, 8)        6.1% (11, 7)        10.0% (12)           5.6% (9)   16.1% (17)      9/84 / 3/96
Promera (2606) + SolMPNN†            0.0% (0, 0)         0.0% (0, 0)          0.0% (0)           0.0% (0)     0.0% (0)      0/84 / 0/96
OpenDDE-v2 + SolMPNN‡                0.0% (0, 0)         0.0% (0, 0)          0.0% (0)           0.0% (0)     0.0% (0)      0/84 / 0/96


Small molecules                 AF3 strict          AF3 DISCO              Boltz-2             ESM2.1            Mol-1          PTX-v1
30 targets, N = 180                   (tgt)               (tgt)          b≤2 (tgt)           ta≤2 (tgt)      ta≤2 (tgt)      ta≤2 (tgt)

HyDeNovo-1.0                  28.3% (20)§           76.1% (27)          83.9% (30)           50.6% (28)     69.4% (29)      82.8% (30)
No MPT                        22.2% (18)§           71.7% (26)          86.1% (30)           63.9% (29)     67.2% (29)      78.3% (30)
RFD4-Proteina Medium           22.2% (21)           62.8% (29)          75.0% (30)           46.1% (27)     44.4% (28)      62.2% (29)
BoltzGen-1                        1.1% (2)          22.8% (20)          63.9% (26)            15.0% (9)      10.6% (8)      22.2% (13)

Sampling. Each method generated six designs per target, with one sequence per backbone and 180 attempts per task. The panel
covers targets released from February 2025 onwards. We matched targets, hotspot lists, binder length ranges and isomeric SMILES
where applicable. SolMPNN denotes SolubleMPNN (T = 0.1). Parentheses give counts of passing designs (n) or targets with a pass
(tgt).
Denominators. All rates use 180 attempts, regardless of AF3 outcome. For HyDeNovo-1.0, non-AF3 predictors scored all 180 designs
in each panel except Mol-1-base on ligand pockets. Numerical errors prevented four predictions. Of 176 scored designs, 125 passed,
giving 125/180 (69.4%) overall. Table A72 examines a separate selection of AF3 passes.
Protein interfaces. Both AF3 endpoints require pTMcoi ≥ 80, min ipAEcoi ≤ 1.5 Å and target-aligned binder RMSD ≤ 2.5 Å over
backbone (BB, primary) or all atoms (AA). Protenix-mini-tmpl v0.5.0 (PTX-m-tmpl) and the ﬁrst single-sequence ESMFold2.1 (ESM2.1)
column require ipTM ≥ 0.8 and taRMSD ≤ 2 Å. The second ESM2.1 column uses ipTM alone. ESM2.1 played no role in preference
training. The last column gives AF3 BB counts for targets with continuous and discontinuous residue numbering after cropping.
Small molecules. ESM2.1, Mol-1 and PTX-v1 require ipTM ≥ 0.8 and taRMSD ≤ 2 Å. Boltz-2 uses the same conﬁdence threshold
with bRMSD ≤ 2 Å.
∗ In one BoltzGen-1 output with SolubleMPNN, 406 of 406 binder side-chain atoms had zero coordinates, compared with none of 424

backbone atoms. This limits interpretation of the all-atom result (0/180 passes versus 19/180 for BB). For BoltzGen-1, we renumbered
the 16 targets with chain breaks after cropping (cb16, n = 96) from 1 to L. The other 14 targets had continuous numbering (cont14,
n = 84).
† The published minibinder conﬁguration used a target template and single-sequence alignment. The developers recommend deep

alignments for non-binder chains. ‡ OpenDDE-v2 used no MSA, template or TFG.
§ For both HyDeNovo-1.0 and No MPT, the 2024 CCD criterion excluded three ligands from AF3 scoring (18 attempts per group). One

further design per group contained an unknown residue. Strict pass rates were 51/162 (31.5%) and 40/162 (24.7%) on supported
targets, respectively, and 51/161 (31.7%) and 40/161 (24.8%) among scored designs (Table A16). RFD4-Proteina and BoltzGen-1
used custom CCD deﬁnitions for all 30 targets.




                                                                  26

## Page 27

HyDeNovo-1.0 Technical Report                                                                                            Hyra Team


Table 4: Local tests of interface design, motif placement and monomer folding. The upper panel covers
interfaces and pockets held out of preference training, together with atomic motifs. The lower panel covers long
chains, nanobodies and geometric constraints. Table A16 reports the separate temporal holdout.

Method                              Designs                   Pass (%)                 Cluster yield (%)                   Coverage

Protein interfaces held out of preference alignment (30 targets)
HyDeNovo-1.0                              180                       31.7                              30.6                      17/30
RFD4-Proteina                             360                       18.6                              16.9                      15/30
BoltzGen                                  180                         6.1                               2.8                      4/30
RFdiffusion3‡                             180                         0.0                               0.0                      0/30
BindCraft                                  67                         7.5                                —                       5/25
Proteina-Complexa                         180                         7.2                                —                       6/30
PXDesign                                  180                         5.6                                —                       5/30

Ligands held out of preference alignment (30 targets, strict / DISCO)
HyDeNovo-1.0                              180               43.3 / 83.9                        41.1 / 75.6                      26/30
RFD4-Proteina                             180               27.8 / 63.3                          24.4 / —                       23/30
BoltzGen                                  120                  0.8 / 8.3                           0.8 / —                       1/20
RFdiffusion3‡                             174                 0.6 / 16.1                           0.6 / —                       1/29
Proteina-Complexa                         162                 0.6 / 16.0                                 —                          —

Indexed atomic motifs (15 conditions across 12 PDB structures)
HyDeNovo-1.0                              300                       53.3                              18.7                      14/15
RFD4-Proteina                             300                       46.0                              16.0                      14/15
BoltzGen                                  300                       40.0                                6.7                     10/15
RFdiffusion3‡                             300                       28.3                                8.7                     10/15

Unindexed atomic motifs (15 conditions across 12 PDB structures)
HyDeNovo-1.0                              180                       44.4                              31.7                      14/15
RFD4-Proteina                             300                       36.0                              18.0                      14/15
The protein and ligand holdouts overlap with pretraining. Coverage counts targets with a pass under the primary criterion (strict for
ligands). Under DISCO, HyDeNovo-1.0 covered all 30 ligands (Table A18). BoltzGen, Proteina-Complexa and RFdiffusion3 evaluated
20, 27 and 29 ligands, respectively. BindCraft retained trajectories for 25 proteins. BoltzGen and RFdiffusion3 did not support
unindexed motifs.
Clustering methods varied. For HyDeNovo-1.0, we clustered generated chains at Foldseek coverage 0.8. ‡ Local RFdiffusion3 runs
used one sequence per backbone. One ligand failed preprocessing, leaving 174 designs. Of these, 1 passed the strict criterion and 28
passed DISCO. Rates across all 180 planned attempts were 0.6% and 15.6%, respectively. Table A7 reports the separate community
PPI test.

Evaluation                                                             Designs HyDeNovo-1.0                         RFD4-Proteina

Monomers, L = 800                                                             24 54.2% (95% CI 35.1–72.1%) 4.2%
Nanobody CDR (10 antigens × 4 VHHs)                                         160 0.0%                                0.0%
Conditioned SS accuracy                                                       64 82.6%                              88.5%
RASA, buried / exposed                                                        40 93.6 / 60.0%                       98.5 / 61.4%
Contacts, H-bond donor / acceptor                                             20 66.7 / 37.5%                       73.3 / 62.5%
Centroid MAE, one / two chains                                                40 6.83 / 9.98 Å                      6.05 / 6.35 Å
Design counts refer to HyDeNovo-1.0. At 800 residues, 13/24 designs passed (Wilson interval), compared with 1/24 for RFD4-Proteina.
Table A15 covers all 192 attempts per model. Strict nanobody passes were 0/160 and 0/240, respectively. SS accuracy averages four
conditioned prompts. Lower centroid error indicates closer agreement. Appendix D covers all 300 prompt tests.




                                                                 27

## Page 28

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table 5: Partner discrimination and structural quality for HyDeNovo-1.0. For designs that passed the local AF3
screen, paired tests assess whether predictors distinguish intended partners from mismatched controls. Table A72
gives results by cohort.

A   Interface conﬁdence and recovery of the designed chain
Predictor                Scored            Small-molecule ipTM                       DNA ipTM              PPI binder RMSD (Å)

                                        SM-77                   OOD25            Fixed      Unﬁxed          Backbone / all-atom

Mol-1-base               308/309         0.948                   0.976           0.821        0.914                     0.59 / 0.76
Boltz-2                  301/309         0.951                   0.965           0.881        0.907                     0.58 / 0.72
Protenix v0.5.0          308/309         0.938                   0.969           0.920        0.921                     0.62 / 0.75
Panel A includes 285 designs that passed the local AF3 screen and 24 PPI decoys formed by cyclically reassigning partners. Medians
use available scores. Mol-1-base and Protenix could not score the same macrocycle (A1EMZ). Boltz-2 did not support eight SM-77
complexes containing iron or haem. Mol-1-base and Protenix used single sequences. For SM-77 and OOD25 ligands, Protenix gave
median aligned RMSDs of 0.36 and 0.32 Å, respectively. Boltz-2 predicted a median pIC50 of 6.25 in both groups.


B   Discrimination of intended and mismatched partners
Predictor                          Score                                 Pairs           AUROC          Wins              Paired p

Boltz-2                            Ligand ipTM                             46             0.888       89.1%           2.02 × 10−8
Boltz-2                            Binding probability                     46             0.784       80.4%           2.97 × 10−7
Boltz-2                            Predicted − log10 IC50                  46             0.700       69.6%           2.06 × 10−4
Protenix-mini, default             PPI ipTM                                24             0.523       54.2%                  0.572
Protenix-mini, template            PPI ipTM                                24             0.835       79.2%           3.81 × 10−5
AF2-IG Multimer                    PPI ipAE (lower is better)              19             0.770       78.9%           4.83 × 10−4
SM-77 decoys were matched by molecular mass (median absolute difference, 3.9 Da). Wins give the fraction of pairs favouring the
intended partner. Wilcoxon signed-rank tests compare paired scores, with unadjusted p values. Neither Mol-1-base nor the Boltz-2
afﬁnity head supplied Flow-DPO preference scores. Ligand ipTM comes from the conﬁdence model. These tests do not measure
binding afﬁnity.


C   Ligand geometry and stereochemistry
Cohort                             Complexes                       Passing all checks                     Majority stereoisomer
                                                                 Generated / refolded                      Generated / refolded

SM-77                                      200                            74.5% / 75.5%                            88.8% / 67.4%
OOD25 ligands                                 51                          92.2% / 94.1%                            96.3% / 55.6%
M-CSA                                         36                          77.8% / 66.7%                             Not applicable
PoseBusters v2 (0.6.5, docking) scored all 287 generated complexes and their AF3 refolds. For M-CSA, 28 of 36 generated complexes
and 24 refolds passed. The last column measures agreement with the most frequent stereoisomer for each target with at least two
chiral designs (98 SM-77 and 27 OOD25 designs). M-CSA had one design per target, so within-target agreement was undeﬁned.
Generated and refolded stereoisomers agreed for 47/99 chiral ligands in SM-77, 14/31 in OOD25 and 14/31 in M-CSA.

Protein interfaces. The two Protenix-mini conﬁgurations differed in both weights and receptor inputs. Median ipTM
for backbone-conditioned designs was 0.149 with the default model and 0.804 with the template model. In decoys, the
corresponding medians were 0.130 and 0.149 (paired p = 0.790). AF2-IG assigned an ipAE below 10 Å to 50 of 60
intended complexes in the temporal holdout and to none of the 20 scored PPI decoys.
Backbone geometry. MolProbity assessed 332 generated structures and their 332 AF3 refolds. Across the eight
generated cohorts, at least 99.84% of residues were in favoured Ramachandran regions and at most 0.043% were
outliers. M-CSA had the lowest favoured fraction. We observed no D-amino acids or cis peptide bonds preceding
residues other than proline. Intrachain clashes at the 0.75 van der Waals threshold ranged from 0.78 to 2.20 per 1,000
atoms.
Structural and sequence comparisons. Of 321 PDB40 queries, 65.7% had a best query-normalized TM-score below
0.5. The median was 0.452. Among 265 sequences, median pseudo-perplexity was 4.60 for ESMC-6B and 5.46 for
ESM2-650M. Table 6 reports a separate comparison without MPT across additional predictors.




                                                                 28

## Page 29

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table 6: Interface conﬁdence across predictors for designs generated without MPT. We report median ipTM by
cohort for designs that passed AF3 screening, receptor RMSD for backbone-conditioned PPIs and discrimination
between intended and mismatched PPI pairs. Tables A53–A56 give coverage and individual metrics.

                                                    Protein ipTM          Ligand ipTM        DNA ipTM            Protein interfaces

Predictor                              Mode       BB      AA     OOD     SM-77     OOD     Fixed / unﬁxed    Tgt (Å)   Decoy AUROC (p)

Predictors absent from preference scoring (2026 releases)

ESMFold2.1∗                       1-seq, PLM    0.881   0.862   0.925     0.843   0.960       0.641/0.816       1.87   0.902 (6.56×10−6 )

SimpleFold2-3B‡                     1-seq, TF   0.487   0.377   0.533     0.805   0.893       0.302/0.596       2.59        0.582 (0.117)

Mol-1-base                          1-seq, PF   0.241   0.265   0.201     0.907   0.980       0.847/0.838     11.53         0.626 (0.067)

OpenDDE-v2                          1-seq, PF   0.186   0.149   0.153     0.886   0.940       0.956/0.920       6.64        0.573 (0.059)

Promera (2606)                      1-seq, PF   0.182   0.172   0.218       n/a      n/a      0.937/0.888     11.30        0.602 (0.071)†

Protenix-v1.0.0 (preference scoring used v0.5.0)

Protenix-v1.0.0                     1-seq, PF   0.225   0.257   0.237     0.955   0.973       0.905/0.865     15.56         0.533 (0.435)

Models or model families represented in preference scoring

Protenix-mini-tmpl v0.5.0§          +tmpl, PF   0.868   0.824   0.934        —       —                  —       0.30   0.873 (1.31×10−5 )

Protenix-mini-default v0.5.0§       1-seq, PF   0.142   0.158   0.161        —       —                  —     15.00         0.439 (0.930)

AF2-IG∥                         +IG, MSA-free   0.821   0.811   0.880       n/a      n/a               n/a        —        0.706 (0.0013)

Boltz-2 conf.                       1-seq, PF   0.492   0.492   0.244     0.917   0.961       0.950/0.965         —         0.667 (0.022)

Protenix v0.5.0 base                1-seq, PF   0.136   0.172   0.166     0.899   0.965       0.914/0.925         —         0.552 (0.233)

Cohorts. Median ipTM uses available scores from 276 designs that passed AF3 screening. PPI cohorts comprise 46 backbone, 46
all-atom and 60 temporal designs. DNA contributed 11 ﬁxed and 13 unﬁxed designs. Of 60 SM-77 designs, 56 contained organic
ligands and four contained single-atom metal ions. ESMFold2.1 and SimpleFold2-3B each scored 55 of the 56 organic cases. Of 40
temporal ligand designs spanning 18 targets, ESMFold2.1 scored 38 and SimpleFold2-3B scored 40. Protenix-v1.0.0, Mol-1 and
OpenDDE each scored 56 organic SM-77 cases and 37 temporal designs. RDKit ETKDG failed on three temporal designs containing
A1EMZ. A further 23 PPI decoys formed by cyclic shifts brought the total to 299.
Modes. A single sequence (1-seq) excludes MSAs and templates. PLM denotes a protein language model, TF a Transformer ﬂow
without Pairformer and PF a Pairformer with diffusion. The sufﬁxes +tmpl and +IG indicate a receptor template and initial guess,
respectively.
Receptors and decoys. Tgt gives median receptor self-RMSD for backbone-conditioned PPIs (23 distinct targets for ESMFold2.1).
The last column gives ipTM AUROC and a one-sided Wilcoxon p value for 23 paired comparisons, or 17 single-chain pairs for AF2-IG.
∗ ESMFold2.1 (biohub/ESMFold2.1, MIT licence, September 2021 cutoff) used its retrained conﬁdence head, four loops in place of the

default 20 and 50 steps. It returned results for 292 of 299 cases.
† Promera (2606) supports only proteins and DNA (199/299). Its iCS score distinguished decoys with an AUROC of 0.701 (p = 0.019).

‡ SimpleFold2-3B used the published weights before exponential averaging, the conﬁdence head, remapped ESM C 6B weights and

E1-600M. It evaluated 294/299 cases and 294/295 after excluding four metal ions.
§ Neither Protenix-mini model in the v0.5.0 family supplied preference scores directly. The models differ in weights and receptor inputs,

precluding a separate estimate of the template effect (Table A55).
∥ ColabDesign evaluated 160 of 175 cases. Its two-chain initial guess excluded 15 cases from three multichain targets (H1, VEGFA and

IL17A). Tables A54–A56 include the full results and the Boltz-2 afﬁnity head, which had no role in preference training.




                                                                   29

## Page 30

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table 7: Physical and sequence properties across preference training schedules. Designs were generated before
preference alignment, after standard alignment or after extended alignment.

                                                  ∆Ebind         Force P95
Alignment                    Updates                                                  NLL          PPL            GO MF              EC
                                               kcal/mol                  eV/Å

No alignment                     None            −95.47                  3.94       1.198          5.71           0.7691        0.8080
Standard                           200           −96.85                  3.31       1.255          4.83           0.7883        0.8281
Extended alignment               1,000             82.40            15871.22        1.947          7.38           0.7396        0.7757
Before heavy-atom relaxation, HyFF-andante estimated interaction energy (∆Ebind ) for 16 ligand complexes and the 95th percentile of
heavy-atom forces for 28, 29 and 30 evaluable PPI complexes, respectively, out of 32 per group. Values are medians across complexes.
Interaction energy is a model estimate distinct from experimental ∆G. HyInv-2.0-Pro gives NLL and HyPLM-MoE-3B gives PPL. GO
MF and EC report zero-shot Fmax on the PDB validation panel. The 200 and 1,000 update schedules differ in duration, learning rate,
warm-up, β and αRPO (Section N.1).



Table 8: Decoder exchange with ﬁxed encoder and generator weights. We compared joint pass rates across two
predictors, interaction energy, ligand pose and DNA backbone geometry.

Fixed-ﬂow decoder swap                PPI hits / n           Dual (%)            ∆Ebind            Ligand (%)              DNA bRMSD

Standard decoder                              6/32                18.8          −52.47                     81.3                  0.466
INT8 SR-polished decoder                      9/32                28.1          −96.85                     75.0                  0.459
Boltz-2, AF2-IG and HyFF-andante assessed 32 matched PPI pairs with ﬁxed ﬂow weights and identical encoder outputs. The paired
difference in joint pass rates was +9.4 percentage points (95% bootstrap CI −6.3 to +25.0, two-sided exact McNemar p = 0.4531).
Interaction energy is in kcal/mol and DNA bRMSD in Å.
Excluding Der f 21 replicate 3, which passed with both decoders, gave 5/31 (16.1%) and 8/31 (25.8%) passes, respectively, with the
same McNemar p value. Table A27 gives the 3 × 2 AF3 comparison.



Table 9: Candidate selection for HyDeNovo-1.0 on the temporal holdout. AF3 evaluated designs selected by
other predictors for 30 targets per task.

Ranking method                                              K=1            K=2             K=3            Best of six        Top 2 of 6

Ligand pockets, strict AF3 criterion
Boltz-2                                                    28.33%         37.07%          39.00%             40.00%            38.33%
Protenix-v1.0.0                                            28.33%         36.13%          40.90%             50.00%            40.00%
Dual RRF (Boltz-2 and Protenix-v1.0.0)                     28.33%         37.57%          41.20%             50.00%            45.00%
Triple RRF (dual plus ESMFold2.1)                          28.33%         36.50%          40.23%             46.67%            41.67%
Four-way RRF (triple plus Mol-1-base)                      28.33%         38.13%          42.53%             50.00%            45.00%

Protein interfaces, all-atom AF3 criterion
Protenix-v1.0.0                                            44.44%         48.87%          50.43%             53.33%            53.33%
Protenix-mini with templates (v0.5.0)                      44.44%         51.23%          54.47%             60.00%            58.33%
Dual RRF (Protenix-v1.0.0 and ESMFold2.1)                  44.44%         48.47%          50.93%             60.00%            56.67%
Triple RRF (dual plus templated Protenix-mini)             44.44%         50.30%          53.63%             60.00%            56.67%
Sampling. At K = 1, pass rates include all 180 designs per task. For K = 2 and 3, we drew 100 subsets of size K per target without
replacement within each draw. Each rate is the fraction of 3,000 selections that passed AF3 evaluation. For six candidates, the ranking
method selects the best design per target (30 designs) or the top two (60 designs). AF3 scores the selections independently. Bold type
marks ties for the highest ﬁrst-choice rate. RRF denotes reciprocal rank fusion.
Subset estimates. Each subset contributed the outcome of its highest-ranked design. Across the 18 estimates, the largest absolute
difference from the mean over all possible subsets was 0.81 percentage points. For each task, we seeded the NumPy random number
generator with 2026 and drew subsets by ranking method in table order, then by pool size (K = 2, then 3) and ascending target
identiﬁer.
For individual designs, pass rates for RFD4-Proteina Medium and BoltzGen-1 were 22.22% and 1.11% for ligands and 18.89% and
0.00% for proteins, respectively (Table 3).




                                                                  30

## Page 31

HyDeNovo-1.0 Technical Report                                                                                                Hyra Team


Table 10: Effect of multimodal preference training. Pass rates include all 958 attempts per group, matched by
task and replicate. Scores were complete for 937 attempts with HyDeNovo-1.0 and 939 with No MPT. A separate
Boltz-2 analysis compared cognate and shufﬂed DNA for 94 designs. Tables A70 and A71 give validation and
length-speciﬁc results. Table A79 reports the community benchmark ablation.

Benchmark / Metric                                    n           No MPT          HyDeNovo-1.0                 Change or interpretation

Temporal holdout (360 attempts per condition without fold conditioning, 161 of 180 ligand attempts scored per condition)

OOD25 SM strict pass (DISCO)                       180 22.22% (71.67%)         28.33% (76.11%)                      +6.11 pp (20/30 tgts)
OOD25 SM all-α (other among passes)                180       88.3% (7.5%)         60.0% (45.1%)            Other passes 3 → 23 (7.67×)
OOD25 PPI all-atom pass (med. taRMSD)              180     42.22% (2.11 Å)       44.44% (1.71 Å)                      +2.22 pp (−0.40 Å)
OOD25 PPI all-α (all-β among passes)               180       56.7% (7.9%)         26.7% (22.5%)                             −30.0 pp all-α

Unconditioned monomers (L = 100–800, 192 attempts per condition)

Monomer all-α (other passes, n)                    192         77.1% (39)             48.4% (66) −28.6 pp, sheet≥ 10% pass 23→54
Monomer pass (med. scRMSD)                         192     77.6% (0.622 Å)       70.3% (0.383 Å)              −7.3 pp, −38.5% scRMSD

Nanobody VHH CDR1–3 (160) and duplex DNA (246 AF3 and 94 Boltz-2 comparisons)

Nanobody bbRMSD ≤ 2 Å (ta≤ 2 & ipAE≤ 5)            160           1/160 (0)              15/160 (5)                       Strict pass 0/160
DNA unﬁxed min ipAE ≤ 1.5 (ta ≤ 3 Å)               150          2.67% (1)               6.67% (8)         2.5× / 8.0×, overall strict 5/246
DNA cognate vs. decoy ∆ipTM (Wilcoxon p) 37/57            +0.0118 (0.065) +0.0248 (5.39×10−4 )                Between groups p = 0.239

No MPT denotes omission of multimodal preference training. Table 2 reports a separate benchmark with 200 attempts per target
condition.
The all-α fraction (H ≥ 35% and E < 5%) includes all designs in its denominator. H and E denote helix and sheet content. In these
rows, parentheses give the indicated percentage or count among passing designs. Other includes every design outside the all-α class.
All-β requires E ≥ 20% and H < 15%.
Of 150 unﬁxed DNA attempts per condition, 37 without MPT and 57 with HyDeNovo-1.0 met the AF3 threshold of min ipAE ≤ 3.0 Å.
For these designs, the last row compares Boltz-2 scores for cognate DNA and GC-matched dinucleotide shufﬂes. The mean margin
was 2.11 times as large for HyDeNovo-1.0 as in the ablation. The between-group test was inconclusive (Table A71).
Nanobody counts. The backbone threshold was met in 1/160 (0.625%) and 15/160 (9.38%) attempts, a 15.0-fold difference. Two
HyDeNovo-1.0 designs lacked backbone scores owing to unknown residues. Among scored designs, 15/158 (9.49%) passed.
Parentheses give counts at the relaxed interface threshold. No attempt in either group met the strict joint criterion.



Table 11: Global function prediction on 187 held-out complexes. Scores are Fmax for each annotation family and
for all classes pooled. Table A64 assesses sensitivity to neighbour count and sequence identity and reports
ﬁve-fold ridge regression results.

Method (187 post-2024 PDBs)                       GO MF          GO BP         GO CC                 EC       InterPro        ALL (5,120)

Training-frequency prior                          0.3192         0.2571        0.4715         0.3339           0.0743              0.2047
HyPLM-MoE-3B NN (k = 25)∗                         0.3746         0.2955        0.5002         0.2898           0.1097              0.2378
ESM-2 650M NN (k = 25)                            0.4262         0.3191        0.5190         0.3828           0.2720              0.2884
ESM-2 650M NN (top-1)                             0.4167         0.3126        0.4993         0.3867           0.4110              0.3472
FuncHead (τ = 0, partner removed)                 0.5098         0.3971        0.5186         0.5213           0.6943              0.4075
Foldseek PDB100 NN (≤30% ID, k = 20)              0.5885         0.5197        0.5475         0.6390           0.8593              0.5496

Zero-shot prediction and retrieval covered 5,120 terms on 187 post-2024 complexes with less than 30% sequence identity to
pretraining structures. The reference set comprised 15,000 pre-2024 training structures and excluded the 256 test entries and all 9xxx
PDB entries. Foldseek matched 182 of 187 queries, with the same count at 50% and 30% identity limits. Table A64 reports sensitivity
to identity and neighbour count and results for cross-validated ridge regression.
∗ HyPLM-MoE-3B (1.005 trillion amino acids, context of 8,190) used the same retrieval set. Its auxiliary structural pool extended to 16

September 2026, which may have favoured its score of 0.2378. This exposure does not affect FuncHead (0.4075) or ESM-2 650M
(0.2884).




                                                                   31

## Page 32

HyDeNovo-1.0 Technical Report                                                                                             Hyra Team


Table 12: Effects of supervision and model capacity on site prediction. Selected variants were evaluated on 240
held-out complexes. Tables A65–A67 give all comparisons, the expanded panel and paired uncertainty estimates.

Predictor (seeds)                    Params    Intact    Removed           PPI / Lig / NA       DT     D-MIS              ∆pc (95% CI)

Distance rule (intact complex)           —    1.0000             —                     —           —   0.4138                        —
RSA (partner removed)                    —    0.5839        0.5839     0.681/0.499/0.572    0.5839     0.6000                        —
Geom + AA MLP (baseline) (3)           4.2k   0.6776        0.6776     0.740/0.632/0.661    0.6776     0.5218                        —

Baseline SiteHead (1)                  3.8k   0.9998        0.5804     0.456/0.577/0.708    0.5624     0.8944                        —

Linear (0%) (3)                        3.8k   0.9999        0.6071     0.472/0.614/0.736    0.5916     0.8350                        —
Linear FT (50%) (3)                    3.8k   0.9996        0.7302     0.676/0.682/0.833    0.6892     0.7871    +0.161 [0.145, 0.177]
Linear, de novo (50%) (3)              3.8k   0.9990        0.7563     0.721/0.699/0.849    0.7068     0.7551    +0.201 [0.185, 0.218]
Linear FT (50/25%) (3)                 3.8k   0.9992        0.7459     0.703/0.691/0.844    0.7294     0.7246                        —
Linear, de novo (50/25%) (3)           3.8k   0.9946        0.7761     0.755/0.714/0.860    0.7590     0.6462    +0.236 [0.217, 0.255]
Linear (100%) (3)                      3.8k   0.6339        0.7913     0.787/0.727/0.861    0.7665     0.3247    +0.259 [0.238, 0.281]

MLP (50/25%) (3)                     594.4k   0.9978        0.8131     0.835/0.731/0.873    0.7959     0.6189    +0.304 [0.285, 0.324]
MLP (100%) (3)                       594.4k   0.6484        0.8198     0.848/0.738/0.874    0.7957     0.3407    +0.312 [0.292, 0.331]

Tx2 (50/25%) (3)                       1.2M   0.9989        0.8144     0.847/0.735/0.861    0.8048     0.4380    +0.323 [0.303, 0.342]
Unf2 (0%) (1)                         28.5M   0.9999        0.5854     0.474/0.599/0.684    0.5065     0.9285    +0.023 [0.006, 0.040]
Unf2 (50%) (2)                        28.5M   0.9998        0.8434     0.884/0.760/0.886    0.6682     0.8105    +0.355 [0.336, 0.375]
Unf2 (50/25%) (2)                     28.5M   0.9987        0.8466     0.887/0.763/0.890    0.8588     0.4693    +0.357 [0.337, 0.378]
Unf2 (100%) (2)                       28.5M   0.6493        0.8561     0.892/0.781/0.895    0.8295     0.2856    +0.363 [0.343, 0.384]

Cohorts. The standard panel includes 240 post-2024 complexes below 30% identity. Excluding 140 entries with at least 30%
sequence identity to test proteins left a maximum identity of 29.9%. The pre-2024 training and validation sets comprised 3,734 and 413
complexes, respectively. Encoding was deterministic (τ = 0). All 29 evaluations used the same labels. The ﬁrst two rows of the full
comparison give direct and stored-feature readouts of the same head.
Variants. Percentages give the fraction of training examples with the partner removed. A second percentage gives the fraction with
synthetic decoys. RSA denotes relative solvent accessibility. FT indicates initialization from baseline weights, Tx2 a two-layer
Transformer head and Unf2 updates to the ﬁnal two model blocks.
Scores. Intact and Removed give mean AUROC across three channels before and after partner removal. PPI, Lig and NA report
individual channels after removal. DT and D-MIS score the true and decoy sites with a decoy present (lower D-MIS is better). The
paired bootstrap (10,000 resamples, 234 complexes) estimates the mean per-complex difference from baseline after removal (∆pc ). All
variants trained with partner removal and evaluated in paired tests had two-sided Wilcoxon p < 10−35 . For Unf2 trained on intact
complexes, p = 0.027. A dash in the last column indicates that no paired estimate is reported.
Decoy interpretation. Training and test decoys share a 6 Å rigid-body placement rule. Evaluation and training with partners removed
do not use this rule. D-MIS can fall below 0.50 after partner removal because decoy anchors lie more than 12 Å from the true site, while
the negative set includes the 8–12 Å rim. Tables A65 and A66 give all 29 evaluations for 240 and 256 complexes.



Table 13: Functional guidance and predicted foldability without MPT. The mean and median summarize the
probability assigned to the requested term before decoding. Foldability is assessed from Boltz-2 predictions.

Guidance            Folded / total       Mean prob.          Median prob.           Folded (%)          95% CI (%)          RMSD (Å)

0.0                         91/96             0.0316                   0.0234               94.8        [88.4, 97.8]              0.491
1.5                         92/96             0.0506                   0.0202               95.8        [89.8, 98.4]              0.434
2.5                         91/96             0.0512                   0.0228               94.8        [88.4, 97.8]              0.533

A design counted as folded if its Boltz-2 RMSD was at most 2 Å. Two-sided 95% Wilson intervals describe the fraction of designs
meeting this threshold. The ﬁnal column gives median RMSD.




                                                                  32

## Page 33

HyDeNovo-1.0 Technical Report                                                                                       Hyra Team



References
Josh Abramson et al. Accurate structure prediction of biomolecular interactions with AlphaFold 3. Nature, 630:493–500, 2024. doi:
   10.1038/s41586-024-07487-w.
Woody Ahern et al. Atom-level enzyme active site scaffolding using RFdiffusion2. Nature Methods, 23:96–105, 2026. doi: 10.1038/
   s41592-025-02975-x.
Apple Machine Learning Research. SimpleFold2-3B model and conﬁdence-head release. Hugging Face, 2026.
Aureka Research. OpenDDE-v2 all-atom co-folding model release. Model repository aurekaresearch/OpenDDE (OpenDDE-v2
   Community License), 2026.
Biohub ESM Team. ESMFold2 and ESMFold2.1: Single-sequence and MSA-conditioned all-atom biomolecular structure predic-
   tion. bioRxiv preprint, https://doi.org/10.64898/2026.06.03.729735, 2026. Model repository: biohub/ESMFold2.1 (MIT license).
Jasper Butcher et al. Atomic functional site scaffolding in biopolymers with RFdiffusion3. Science, 2026. doi: 10.1126/science.
   aeh2982.
Martin Buttenschoen, Garrett M. Morris, and Charlotte M. Deane. PoseBusters: AI-based docking methods fail to generate physi-
   cally valid poses or generalise to novel sequences. Chemical Science, 2024.
Xinshi Chen et al. Protenix: Advancing structure prediction through a comprehensive AlphaFold 3 reproduction. bioRxiv preprint,
   https://doi.org/10.1101/2025.01.08.631967, 2025.
Yehlin Cho et al. Protein Hunter: Exploiting structure hallucination within diffusion for protein design. bioRxiv preprint, https:
   //doi.org/10.1101/2025.10.10.681530, 2025.
Nathaniel Corley et al. Biomolecular design through latent reasoning with RFD4-Proteina. bioRxiv preprint, https://doi.org/10.
   64898/2026.11.12.766037, 2026. Benchmark snapshot of 21 October 2026.
Justas Dauparas et al. Robust deep learning–based protein sequence design using ProteinMPNN. Science, 378:49–56, 2022. doi:
   10.1126/science.add2187.
Kieran Didi et al. Scaling atomistic protein binder design with generative pretraining and test-time compute. arXiv:2603.27950,
   2026.
Janani Durairaj et al. PLINDER: The protein–ligand interactions dataset and evaluation resource. bioRxiv preprint, https://doi.
   org/10.1101/2024.07.17.603955, 2024.
Jonathan Ho and Tim Salimans. Classiﬁer-free diffusion guidance. arXiv:2207.12598, 2022.
Hyra Team. HyInv 2.0 technical report. Technical report, Tencent Hunyuan AI4Science, December 2026a.
Hyra Team. HyPLM-MoE-3B technical report. Technical report, Tencent Hunyuan AI4Science, December 2026b.
John Jumper et al. Highly accurate protein structure prediction with AlphaFold. Nature, 596:583–589, 2021. doi: 10.1038/
   s41586-021-03819-2.
Diederik P. Kingma and Max Welling. Auto-encoding variational Bayes. In International Conference on Learning Representations,
   2014.
Daniel S. Levine et al. The Open Molecules 2025 (OMol25) dataset, evaluations, and models. arXiv:2505.08762, 2025.
Zeming Lin et al. Evolutionary-scale prediction of atomic-level protein structure with a language model. Science, 379:1123–1130,
   2023. doi: 10.1126/science.ade2574.
Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel, and Matt Le. Flow matching for generative modeling. In
   International Conference on Learning Representations, 2023.
Microsoft Research. BioEmu2 preview model release. Model repository microsoft/bioemu2 (MIT license), 2026.
Molence-Bio. Mol-1-base all-atom co-folding model release. Model repository Molence-Bio/Mol-1 (Apache-2.0 license), 2026.
Martin Pacesa et al. One-shot design of functional protein binders with BindCraft. Nature, 646:483–492, 2025. doi: 10.1038/
   s41586-025-09429-6.
Saro Passaro et al. Boltz-2: Towards accurate and efﬁcient binding afﬁnity prediction. bioRxiv preprint, https://doi.org/10.1101/
   2025.06.14.659707, 2025.
Promera Authors. Promera (2606) co-folding and binder-design model release. Code repository bjing2016/promera; weights
   bjing-mit/promera (MIT license), 2026.
Protenix Team et al. PXDesign: Fast, modular, and accurate de novo design of protein binders. bioRxiv preprint, https://doi.org/
   10.1101/2025.08.15.670450, 2025.
Rafael Rafailov, Archit Sharma, Eric Mitchell, Stefano Ermon, Christopher D. Manning, and Chelsea Finn. Direct preference
   optimization: Your language model is secretly a reward model. In Advances in Neural Information Processing Systems, 2023.
Jarrid Rector-Brooks et al. General multimodal protein design enables DNA-encoding of chemistry. arXiv:2604.05181, 2026.
António J. M. Ribeiro et al. Mechanism and catalytic site atlas (M-CSA): a database of enzyme reaction mechanisms and active
   sites. Nucleic Acids Research, 46:D618–D623, 2018. doi: 10.1093/nar/gkx1012.
Hannes Stark et al. BoltzGen: Toward universal binder design. bioRxiv preprint, https://doi.org/10.1101/2025.11.20.689494,
   2025.
Michel van Kempen et al. Fast and accurate protein structure search with Foldseek. Nature Biotechnology, 42:243–246, 2024. doi:
   10.1038/s41587-023-01773-0.
Joseph L. Watson et al. De novo design of protein structure and function with RFdiffusion. Nature, 620:1089–1100, 2023. doi:
   10.1038/s41586-023-06415-8.
Zachary Wu et al. Designing enzymes for new-to-nature chemistry and non-natural substrates with AlphaProtein Novo. bioRxiv
   preprint, https://doi.org/10.64898/2026.10.01.756017, 2026.
Jingfeng Yao, Bin Yang, and Xinggang Wang. Reconstruction vs. generation: Taming optimization dilemma in latent diffusion
   models. In Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition, 2025. arXiv:2501.01423.
Odin Zhang et al. ODesign: A world model for biomolecular interaction design. arXiv:2510.22304, 2025.




                                                               33

## Page 34

HyDeNovo-1.0 Technical Report                                                               Hyra Team



Supplementary information

Comparisons across methods. Tables A4 and A6–A8 cover tasks and sampling budgets. Tables A14
and A19 compare methods at matched chain lengths and under identical geometric constraints, respec-
tively. Tables A77 and A78 report results by target.
Training and inference. Table A79 compares HyDeNovo-1.0 with and without multimodal preference
training, with RFD4-Proteina High as a reference. Table A68 reports decoder latency on one device.
Figure 4c compares generation times across methods.
Data and analysis code. Benchmark results on GitHub and statistical supplement attached to this PDF
(p. 35).

Benchmark design and results

A    Evaluation criteria, statistical analysis and data provenance                     A1–A5        35
B    Comparison sets, budgets and local replications                                   A6–A8        39
C    Results for individual targets and chain lengths                                 A9–A18        41
D    Geometric prompts and nanobody evaluation                                       A19–A21        50

Model architecture, training and evaluation

E    Preference training, physical diagnostics and selection                         A22–A29        52
F    Functional prediction and guidance                                              A30–A35        55
G    Reconstruction and numerical precision                                          A36–A39        56
H    Architecture, training schedule and data                                        A40–A46        59

Generalisability and robustness

I    Variation across targets, structural quality and novelty                        A47–A52        62
J    Cross-predictor tests and temporal benchmarks                                   A53–A57        66
K    Stereochemistry, speciﬁcity, dynamics and ligand controls                       A58–A63        70
L    External annotation and partner-removal comparisons                             A64–A67        73
M    Decoder performance, site prediction and model selection                        A68–A72        77

Further details

N    Model and evaluation details                                                                   80
O    Public benchmark, local comparisons and MPT ablation                            A73–A79        85
P    Author information                                                                             90


Notation

PPI denotes a protein–protein interaction. BB (backbone) and AA (all-atom) describe the target input in
the community benchmark. In the temporal holdout they specify which atoms enter the RMSD calcula-
tion for the same designs. SM denotes a small molecule and pp percentage points. Release dates and
similarity ﬁlters deﬁne the out-of-distribution (OOD) panel.
RMSD is the root-mean-square deviation between corresponding atoms. Target-aligned RMSD
(taRMSD) measures placement relative to a partner. Self-consistency RMSD (scRMSD) measures agree-
ment after alignment on the designed chain. Higher ipTM and lower ipAE indicate greater conﬁdence
in the interface. Scales and thresholds vary by analysis.




                                                  34

## Page 35

HyDeNovo-1.0 Technical Report                                                                      Hyra Team



A Evaluation criteria, statistical analysis and data provenance

Primary and local criteria. For the community benchmark (Table 2), we applied the published criteria
(Appendix O) to predictions from the ofﬁcial AF3 weights (af3.bin.zst) (Abramson et al., 2024). Local
analyses used the thresholds, atom selections and ﬁlters in Table A1. We report pTMcoi and ipTMcoi on
a 0–100 scale and min ipAEcoi in Å. Unsupported Chemical Component Dictionary (CCD) entries, failed
ﬁlters and missing predictions counted as failures.

Incomplete predictions. Of 33,600 HyDeNovo-1.0 designs, 33,467 had complete scores. Unknown
residues accounted for 79 of the 133 incomplete cases (one all-atom protein input, 28 ligands and 50
catalytic scaffolds). Of the remaining 54 M-CSA designs, four failed the sequence ﬁlter and 50 lacked
complete motif RMSD measurements.

Distinct solutions. For each target condition, we clustered all 200 generated chains with Foldseek (van
Kempen et al., 2024) (TM-score threshold 0.5, bidirectional coverage 0.8, no minimum sequence identity).
We counted clusters containing at least one design that passed the local criteria. Table A3 compares this
yield with that obtained by clustering only passing chains or their refolds. We used published cluster
assignments for the reference methods.

Statistical inference. Wilson intervals describe per-design pass rates and do not account for variation
across targets (Tables A2 and A75). For paired differences, we resampled targets, motif structures or
chain lengths to obtain pointwise intervals and used two-sided bootstrap tests with an add-one cor-
rection. We applied Holm correction separately to 19 pass-rate tests, four ligand cluster tests and ﬁve
ablation contrasts. For local criteria, we adjusted 19 pass-rate tests and 16 cluster tests separately. Results
for the three DNA targets are descriptive.
We used Boltz-2, AlphaFold2 with an initial guess (AF2-IG) and Protenix for alignment diagnostics,
candidate selection, exploratory long-chain analyses and cross-predictor comparisons (Section 3.4).

Data and code availability

Public release. The GitHub repository Tencent-Hunyuan/Hyra-results (revision 8b601e8) contains the
model card and benchmark results for HyDeNovo-1.0. Two CSV ﬁles report pass counts and target
coverage for HyDeNovo-1.0 and RFD4-Proteina High (Table 2) and the ﬁve paired comparisons between
them (Table A4).

   HyDeNovo-1.0-statistics.zip         Statistical supplement
SHA-256 e548942c03dc624ac038318833c36031a3b59649a5a06dd8460aa182ba3c6257

Use the paperclip above or the Attachments pane to save the ZIP ﬁle. If your browser hides attachments,
open the PDF in a desktop reader. The same archive accompanies the report.
The archive contains target-level counts, joint frequencies of threshold outcomes, public reference data
and analysis code. Follow the README to verify SHA256SUMS and install the listed dependencies. Run
python3 reproduce.py to regenerate and check 14 result tables, including the paired comparisons and
sensitivity analyses. The code uses aggregate data. Repeating the structural checks in Table A75 requires
the original coordinates.
Evaluation cohorts. In addition to the community benchmark, we ran 1,140 local assessments of protein
interfaces, ligand pockets, motif scaffolding and geometric constraints. A separate ablation used 958
matched attempts per condition. Public counts come from the RFD4-Proteina manuscript data of 21
October 2026 (Appendix O).
Additional analyses. Table 3 reports the temporal comparison and predictor coverage. We also assessed
stereochemistry, conformational ensembles, DNA sequence speciﬁcity and functional annotation. The
site prediction panels comprised 240 and 256 complexes. For some bootstrap analyses, only summary
statistics are available.
Other materials. Institutional policies govern access to individual structures and predictions, pretrain-
ing exclusion lists and training code. The AF3 parameters have a separate licence. The companion
reports describe the sequence models (Hyra Team, 2026a;b).




                                                      35

## Page 36

HyDeNovo-1.0 Technical Report                                                                                                   Hyra Team


Table A1: Local AF3 criteria and preliminary ﬁlters. Appendix O deﬁnes the main benchmark criteria.

Endpoint / ﬁlter          Local scoring criterion                                   Alignment mask & notes
Refolding criteria
PPI (primary: ppi)          pTMcoi ≥ 80, min ipAEcoi ≤ 1.5 Å, target-bb-aligned    Align: non-COI target bb; subset: all COI protein
                            binder-atom RMSD ≤ 2.5 Å                               atoms (no clash term)
PPI sensitivity (bb-only)   pTMcoi ≥ 80, min ipAEcoi ≤ 1.5 Å, target-bb-aligned    Align: non-COI target bb; subset: COI protein bb excl.
                            binder-bb RMSD ≤ 2.5 Å                                 OXT
Ligand: strict (sm-binder) min ipAEcoi ≤ 1.5 Å, ipTMcoi ≥ 80, bb-RMSD ≤ 1.5 Å,     Align: protein bb; ligand subset: heavy atoms (no
                            bb-aligned ligand RMSD ≤ 5.0 Å                         clash term)
Ligand: DISCO               Protein bb-RMSD ≤ 2.0 Å, max bb-aligned                Align: protein bb; no conﬁdence or clash gate;
(non-nested)                ligand-centroid distance ≤ 2.0 Å                       non-nested with strict
M-CSA enzymes (ame)         min ipAEcoi < 1.5 Å (strict <), bb-RMSD ≤ 2.0 Å, motif Only pass predicate enforcing inter-residue
                            all-atom RMSD ≤ 1.5 Å, polymer–ligand 1.5 Å clash ≤ 0 polymer–ligand clash = 0
Atomic motifs (idx / unidx) Protein bb-RMSD ≤ 2.0 Å, motif all-atom RMSD ≤ 2.0 Å, Align/subset: conditioned motif atoms (no conﬁdence
                            motif Cα RMSD ≤ 1.0 Å                                  gate)
Duplex DNA (dna)            min ipAEcoi ≤ 1.5 Å, target-aligned binder-atom RMSD   Align: conditioned target/DNA; subset: COI protein
                            ≤ 8.0 Å                                                atoms (bb sensitivity ≤ 8.0 Å)
Monomers                    Refolded protein-backbone RMSD ≤ 1.5 Å (secondary      Align/subset: protein backbone
(unconditional)             diagnostic ≤ 2 Å)
Nanobody CDR                min ipAEcoi ≤ 2.0 Å, target-aligned binder-atom RMSD   Align: conditioned target; subset: COI protein atoms
(antibody)                  ≤ 2.0 Å                                                (no ipTM/pLDDT gate)

Pre-oracle ﬁlters (applied before AF3 refolding)
Unknown residues          Generated unknown residues ≤ 0                            Applies to all designs; failures count as fails in
                                                                                    attempt denominators
Sequence adherence        Conditioned sequence violations ≤ 0                       Applies to all tagged design tasks
Unindexed mapping         Unmapped tokens ≤ 0, mismatches ≤ 0                       Applies to unindexed motif scaffolding

We report pTMcoi and ipTMcoi on a 0–100 scale and min ipAEcoi in Å. Thresholds are inclusive (≤, ≥) except for M-CSA
min ipAEcoi < 1.5 Å. Attempts with missing scores, unsupported CCD entries or failed preliminary checks count as failures. The
insertion or motif RMSD ﬁlter (≤ 1.0 Å) and polymer–ligand clash ﬁlter (count = 0) apply only where indicated.



Table A2: Local pass rates, score completeness and Wilson intervals. The ﬁrst seven rows use 200 attempts per
target. We clustered all generated chains before counting clusters with at least one pass.

Endpoint                             Attempts       Complete        Passes       Pass (%)        95% CI (%)        Clusters        Yield (%)
HyDeNovo-1.0, local criteria (200 attempts per target condition)
PPI backbone                             4,800           4,800        1,512           31.5       [30.2, 32.8]            812             16.9
PPI all-atom                             4,800           4,799        1,370           28.5       [27.3, 29.8]            781             16.3
Ligand, strict                          15,400          15,372        4,748           30.8       [30.1, 31.6]          2,215             14.4
Ligand, DISCO                           15,400          15,372       11,202           72.7       [72.0, 73.4]          3,941             25.6
M-CSA                                    7,400           7,296        1,108           15.0       [14.2, 15.8]            934             12.6
DNA, unﬁxed                                600             600           18            3.0          [1.9, 4.7]            12              2.0
DNA, ﬁxed                                  600             600           11            1.8          [1.0, 3.3]             7              1.2
HyDeNovo-1.0, auxiliary evaluation
Motif, indexed                              300            300          160           53.3       [47.7, 58.9]             56             18.7
Motif, unindexed                            180            180           80           44.4       [37.4, 51.7]             57             31.7
RL-holdout PPI                              180            180           57           31.7       [25.3, 38.8]             55             30.6
RL-holdout ligand, strict                   180            180           78           43.3       [36.3, 50.6]             74             41.1
RL-holdout ligand, DISCO                    180            180          151           83.9       [77.8, 88.5]            136             75.6
Separate nanobody evaluation
Nanobody CDR, HyDeNovo-1.0                  160            158             0           0.0          [0.0, 2.3]              0             0.0
Nanobody CDR, No MPT                        160            160             0           0.0          [0.0, 2.3]              0             0.0

All attempts enter the denominator. Strict and DISCO rates refer to the same ligand designs. Of 33,600 primary attempts (replicates
0–199), 33,467 had complete metrics. The remaining 133 counted as failures, including 79 with unknown residues (1 all-atom PPI, 28
ligand and 50 M-CSA, Table A39). Four M-CSA attempts failed the sequence check and 50 lacked motif RMSDs after AF3 evaluation.
Wilson intervals describe per-attempt pass rates. Cluster yields are non-binomial. Foldseek used generated chains at −c 0.8 (Table A3).
The auxiliary rows cover 840 of 1,140 attempts, excluding 300 tests of geometric constraints. Table A18 gives ligand results by target.
Two HyDeNovo-1.0 nanobody designs contained unknown residues and lacked complete scores.




                                                                  36

## Page 37

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team


Table A3: Effect of clustering procedure on yield. The upper panel compares three procedures for HyDeNovo-1.0
under local criteria. The lower panel varies which structures enter the analysis for designs generated without MPT.

Endpoint                          Passes             Full cohort           Passing only         ∆ clusters (pp)               Refolded
PPI backbone               1,512 (31.5%)            812 (16.9%)             824 (17.2%)            −12 (−0.25)              474 (9.9%)
PPI all-atom               1,370 (28.5%)            781 (16.3%)             777 (16.2%)             +4 (+0.08)             480 (10.0%)
Ligand, strict             4,748 (30.8%)          2,215 (14.4%)           2,220 (14.4%)             −5 (−0.03)           1,713 (11.1%)
Ligand, DISCO             11,202 (72.7%)          3,941 (25.6%)           3,947 (25.6%)             −6 (−0.04)           2,881 (18.7%)
M-CSA enzymes              1,108 (15.0%)            934 (12.6%)             935 (12.6%)             −1 (−0.01)             895 (12.1%)
DNA, unﬁxed                     18 (3.0%)              12 (2.0%)               12 (2.0%)               0 (0.00)               11 (1.8%)
DNA, ﬁxed                       11 (1.8%)               7 (1.2%)                8 (1.3%)            −1 (−0.17)                 7 (1.2%)
All 33,600 generated structures were available for HyDeNovo-1.0. Foldseek used a TM-score threshold of 0.5 and –alignment-type 1
–cov-mode 0. Percentages include all attempts for each endpoint.
Full cohort. Following the reference procedure in rfproteina, we clustered all 200 generated chains per target condition at −c 0.8 and
counted clusters containing at least one design that passed the local criteria. Table A2 reports these counts. Table 2 applies
benchmark criteria to the same attempts.
Passing only. At each endpoint we clustered only passing generated chains (−c 0.8). The difference (∆, full cohort minus passing
only) ranged from −12 to +4 clusters (−0.25 to +0.08 percentage points). On SM-77, 4,496 designs met both criteria, 252 met only the
strict criterion and 6,706 met only DISCO. Together, 11,454 met at least one criterion.
Refolded. The last column uses the AF3-refolded chains of passing designs without a minimum coverage requirement (−c 0.0). Both
the structure source and coverage setting change in this comparison.


Panel without MPT              Attempts            Passes               Full or union         Passing only             ∆ clusters (pp)
Subset with complete coordinates (2,530 unique attempts)
PPI backbone                          480              145               129 (26.9%)            130 (27.1%)                  −1 (−0.2)
PPI all-atom                          288                73               67 (23.3%)              67 (23.3%)                    0 (0.0)
Ligand, strict                        924              308               268 (29.0%)            272 (29.4%)                  −4 (−0.4)
Ligand, DISCO                         924              646               514 (55.6%)            518 (56.1%)                  −4 (−0.4)
M-CSA enzymes                         592              101               100 (16.9%)            100 (16.9%)                     0 (0.0)
DNA, unﬁxed                           150                 3                 3 (2.0%)                3 (2.0%)                    0 (0.0)
DNA, ﬁxed                              96                 2                 2 (2.1%)                2 (2.1%)                    0 (0.0)
SM-77 cohort meeting either the strict or DISCO criterion (10,889 designs)
Ligand, strict                    15,400             4,889           2,175 (14.1%)            2,196 (14.3%)               −21 (−0.14)
Ligand, DISCO                     15,400            10,565           3,623 (23.5%)            3,641 (23.6%)               −18 (−0.12)
Population sensitivity. All rows use generated chains at −c 0.8. Within this subset of 2,530 designs, clustering all chains ﬁrst changed
yields by −0.4 to 0.0 percentage points relative to clustering only passing chains. The two ligand rows describe the same attempts in
each cohort.
For this ligand cohort, 4,565 designs passed both criteria and 324 passed only the strict criterion. Clustering the 10,889 designs that
passed either criterion gave 3,718 clusters. With input order ﬁxed, we counted clusters containing a pass separately for each criterion.




                                                                   37

## Page 38

HyDeNovo-1.0 Technical Report                                                                                           Hyra Team


Table A4: Paired bootstrap tests for pass-rate differences in Table 2 and in local comparisons. We used 10,000
resamples, add-one p values and Holm–Bonferroni correction across 19 tests (pHolm ).

Comparison (pass rate)                        Units     HyDeNovo-1.0        Ref.     ∆ (pp)       95% CI (pp)           p       pHolm
Benchmark results at 200 attempts per target vs. RFD4-Proteina High      Paired comparisons (CSV)
PPI backbone                                     24               32.0      19.3      +12.7      [+6.3, +19.3]     0.0002     0.0038
PPI all-atom                                     24               29.2      16.9      +12.3      [+6.2, +19.1]     0.0002     0.0038
Ligand strict                                    77               30.8      34.3       -3.5         [-6.5, -0.3]   0.0302     0.2114
Ligand DISCO                                     77               72.7      64.7       +8.1      [+4.5, +11.5]     0.0002     0.0038
M-CSA enzymes                                    37               15.0      14.7       +0.3        [-2.0, +2.8]    0.8013     0.8013
Additional public comparisons at 200 attempts per target
PPI backbone vs. RFD4-Proteina Search*           24               32.0      28.1       +3.9       [-2.8, +10.6]    0.2604     0.7811
Ligand strict vs. RFD4-Proteina Search*          77               30.8      46.6      -15.8      [-19.2, -12.4]    0.0002     0.0038
Ligand DISCO vs. RFD4-Proteina Search*           77               72.7      76.4       -3.7         [-7.0, -0.5]   0.0244     0.1952
M-CSA vs. RFD4-Proteina Search*                  37               15.0      18.7       -3.7         [-6.9, -0.2]   0.0368     0.2208
PPI all-atom vs. BindCraft*                      24               29.2       9.9      +19.3     [+12.8, +26.0]     0.0002     0.0038
PPI all-atom vs. BoltzGen                        24               29.2       4.8      +24.4     [+17.4, +31.7]     0.0002     0.0038
PPI all-atom vs. Proteina-Complexa               24               29.2       4.5      +24.7     [+17.4, +32.6]     0.0002     0.0038
PPI all-atom vs. RFdiffusion3                    24               29.2       3.6      +25.6     [+17.7, +34.2]     0.0002     0.0038
M-CSA vs. AlphaProtein-novo                      37               15.0       8.0       +7.0        [+4.5, +9.6]    0.0002     0.0038
M-CSA vs. RFdiffusion3                           37               15.0       3.3      +11.8      [+8.0, +16.2]     0.0002     0.0038
M-CSA vs. RFdiffusion2                           37               15.0       0.8      +14.2      [+9.3, +19.6]     0.0002     0.0038
Local comparisons with RFD4-Proteina by motif structure or monomer length
Motif indexed (12 PDB; 15 cond.)                 12               53.3      46.0       +7.3       [-7.1, +18.4]    0.3090     0.7811
Motif unindexed (12 PDB; 15 cond.)               12               44.4      36.0       +8.4       [-1.8, +17.0]    0.1100     0.5499
Monomers, 8 lengths weighted equally              8               70.3      60.6       +9.7       [-3.3, +24.3]    0.1586     0.6343

Bold adjusted p values are below 0.05. The ﬁrst two blocks use results from Table 2, including conﬁrmed protein interface passes
(Table A75). We calculated differences before rounding. Intervals are pointwise. We omitted DNA because there are only three targets
(minimum two-sided sign-ﬂip p = 0.25).
Motif comparisons group the 15 conditions into 12 structures, with two conditions for 1QJG and three for 7MRX. Giving each structure
equal weight yields differences of +4.2 points (p = 0.5621) for indexed and +6.2 points (p = 0.1816) for unindexed motifs. Monomer
lengths carry equal weight (exact sign-ﬂip p = 0.2422).



Table A5: Cluster yields under local scoring rules. The 16 comparisons use the passing designs in Table A6. Only
for ligands did the local and published numerical criteria select identical designs (Table A76).

Comparison (cluster yield)                    Units     HyDeNovo-1.0        Ref.     ∆ (pp)       95% CI (pp)           p       pHolm
Uniform 200-design/target unique-cluster rate vs. RFD4-Proteina High
PPI backbone                                     24               16.9      10.6       +6.3      [+2.8, +10.1]     0.0002     0.0032
PPI all-atom                                     24               16.3       9.6       +6.7      [+2.8, +10.9]     0.0002     0.0032
Ligand strict                                    77               14.4      14.3      +0.06        [-1.0, +1.1]    0.9139     1.0000
Ligand DISCO                                     77               25.6      23.3       +2.3       [+1.0, +3.6]     0.0006     0.0032
M-CSA enzymes                                    37               12.6      12.1       +0.6        [-1.4, +2.6]    0.5967     1.0000
Additional comparisons at 200 attempts per target
PPI backbone vs. RFD4-Proteina Search*           24               16.9      14.9       +2.0        [-1.4, +5.6]    0.2578     0.7733
Ligand strict vs. RFD4-Proteina Search*          77               14.4      20.9       -6.6         [-7.8, -5.3]   0.0002     0.0032
Ligand DISCO vs. RFD4-Proteina Search*           77               25.6      29.4       -3.8         [-5.3, -2.4]   0.0002     0.0032
M-CSA vs. RFD4-Proteina Search*                  37               12.6      16.6       -4.0         [-6.8, -1.3]   0.0036     0.0144
PPI all-atom vs. BindCraft*                      24               16.3       5.9      +10.4      [+6.5, +14.7]     0.0002     0.0032
PPI all-atom vs. BoltzGen                        24               16.3       1.3      +15.0     [+10.3, +20.0]     0.0002     0.0032
PPI all-atom vs. Proteina-Complexa               24               16.3       1.9      +14.4     [+10.2, +19.1]     0.0002     0.0032
PPI all-atom vs. RFdiffusion3                    24               16.3       1.9      +14.4      [+9.7, +19.6]     0.0002     0.0032
M-CSA vs. AlphaProtein-novo                      37               12.6       5.7       +6.9       [+4.8, +9.2]     0.0002     0.0032
M-CSA vs. RFdiffusion3                           37               12.6       2.4      +10.2      [+7.3, +13.4]     0.0002     0.0032
M-CSA vs. RFdiffusion2                           37               12.6       0.8      +11.8      [+8.2, +15.8]     0.0002     0.0032

Bold adjusted p values are below 0.05. Yield is the number of clusters with a pass per 100 attempts. Each target contributes 200
structures before ﬁltering. The 16 contrasts form a separate Holm family. We scored HyDeNovo designs locally. The ligand pass sets
match those in Table 2. Table A76 adjusts the four ligand contrasts separately. Asterisks indicate search or optimization.




                                                                 38

## Page 39

HyDeNovo-1.0 Technical Report                                                                               Hyra Team



B Methods, sampling depth and local comparisons

Table A6 shows local results for HyDeNovo-1.0 and published reference results at 200 designs per
target (Corley et al., 2026). Local AF3 evaluations of RFD4-Proteina, PXDesign, BindCraft, BoltzGen,
Proteina-Complexa and RFdiffusion3 varied in sampling depth by method and task (Table A7). For Bind-
Craft we report both retained trajectories and all attempts. RFdiffusion3 used a non-default Nseq = 1.
Table A8 compares cluster yields at matched sampling depth without MPT.

Table A6: Pass rates and cluster yields at 200 attempts per target. We scored HyDeNovo-1.0 designs locally
(Table A1) and used published results for the reference methods. Complete counts designs with all local scores or
those the source marked as scored. Table A75 compares local and public criteria (Table 2).

             Method                             Origin Attempts Complete Targets Pass (%) Clusters (%)
             PPI backbone
             HyDeNovo-1.0                        Local     4,800    4,800     24        31.5         16.9
             RFD4-Proteina High              Published     4,800    4,800     24        19.3         10.6
             RFD4-Proteina Medium            Published     4,800    4,800     24        17.0          9.7
             RFD4-Proteina Low               Published     4,800    4,800     24        13.7          7.7
             ESMFold2                        Published     4,800    4,800     24         8.9          2.5
             RFD4-Proteina Search            Published     4,800    4,800     24        28.1         14.9
             PPI all-atom
             HyDeNovo-1.0                        Local     4,800    4,799     24        28.5         16.3
             RFD4-Proteina High              Published     4,800    4,800     24        16.9          9.6
             BoltzGen                        Published     4,800    4,800     24         4.8          1.3
             RFdiffusion3                    Published     4,800    4,800     24         3.6          1.9
             RFdiffusion                     Published     4,800    4,800     24         2.6          0.8
             Genie3                          Published     4,800    4,800     24         0.7          0.5
             Proteina-Complexa               Published     4,800    4,800     24         4.5          1.9
             ODesign                         Published     4,800    4,800     24         1.5          1.3
             BindCraft                       Published     4,800    4,800     24         9.9          5.9
             BindCraft2                      Published     4,800    4,800     24         7.2          4.8
             Protein-Hunter                  Published     4,800    4,800     24         6.9          4.1
             Ligand, strict (unﬁxed unless marked ﬁxed)
             HyDeNovo-1.0                        Local    15,400   15,372     77        30.8         14.4
             RFD4-Proteina High              Published    15,400   15,400     77        34.3         14.3
             RFD4-Proteina Medium            Published    15,400   15,400     77        29.8         12.6
             RFD4-Proteina Low               Published    15,400   15,400     77        29.0         12.1
             BoltzGen                        Published    15,400   15,400     77         4.0          1.3
             RFdiffusion3                    Published    15,400   15,400     77         3.6          2.4
             DISCO                           Published    15,400   15,400     77         2.6          1.6
             RFD4-Proteina High (ﬁxed)       Published    15,400   15,400     77        15.9          8.1
             Proteina-Complexa (ﬁxed)        Published    15,400   15,400     77         0.1          0.1
             ODesign (ﬁxed)                  Published    15,400   15,400     77         0.1          0.1
             RFD4-Proteina Search            Published    15,400   15,400     77        46.6         20.9
             Protein-Hunter                  Published    15,400   15,400     77         0.8          0.7
             Ligand, DISCO (unﬁxed unless marked ﬁxed)
             HyDeNovo-1.0                        Local    15,400   15,372     77        72.7         25.6
             RFD4-Proteina High              Published    15,400   15,400     77        64.7         23.3
             RFD4-Proteina Medium            Published    15,400   15,400     77        60.9         21.6
             RFD4-Proteina Low               Published    15,400   15,400     77        62.0         21.4
             BoltzGen                        Published    15,400   15,400     77        27.7          6.1
             RFdiffusion3                    Published    15,400   15,400     77        25.9         12.9
             DISCO                           Published    15,400   15,400     77        31.3         10.5
             RFD4-Proteina High (ﬁxed)       Published    15,400   15,400     77        45.3         19.2
             Proteina-Complexa (ﬁxed)        Published    15,400   15,400     77        14.8         12.2
             ODesign (ﬁxed)                  Published    15,400   15,400     77         1.6          1.0
             RFD4-Proteina Search            Published    15,400   15,400     77        76.4         29.4
             Protein-Hunter                  Published    15,400   15,400     77         4.0          2.4
             M-CSA
             HyDeNovo-1.0                        Local     7,400    7,296     37        15.0         12.6
             RFD4-Proteina High              Published     7,400    7,400     37        14.7         12.1
                                                                                   Continued on next page


                                                          39

## Page 40

HyDeNovo-1.0 Technical Report                                                                                                 Hyra Team


                 Continued
                 Method                                Origin Attempts Complete Targets Pass (%) Clusters (%)
                 RFD4-Proteina Medium                Published      7,400       7,400          37     12.3           10.6
                 RFD4-Proteina Low                   Published      7,400       7,400          37     12.1            9.8
                 RFdiffusion3                        Published      7,400       7,400          37      3.3            2.4
                 AlphaProtein-novo                   Published      7,400       7,400          37      8.0            5.7
                 AlphaProtein-novo + LigandMPNN      Published      7,400       7,400          37      7.4            5.4
                 RFdiffusion2                        Published      7,400       7,400          37      0.8            0.8
                 Proteina-Complexa                   Published      7,400       7,400          37      3.3            2.3
                 ODesign                             Published      7,400       7,400          37      0.9            0.3
                 RFD4-Proteina Search                Published      7,400       7,400          37     18.7           16.6
                 DNA
                 HyDeNovo-1.0                            Local          600       600          3       3.0              2.0
                 RFD4-Proteina High                  Published          600       600          3       3.5              3.5
                 RFD4-Proteina Medium                Published          600       600          3       3.0              3.0
                 RFD4-Proteina Low                   Published          600       600          3       2.8              2.8
                 BoltzGen                            Published          600       600          3       0.8              0.8
                 RFdiffusion3                        Published          600       600          3       0.8              0.5
                 RFD4-Proteina High (ﬁxed)           Published          600       600          3       2.2              2.0
                 ODesign                             Published          600       600          3       0.0              0.0
                 RFD4-Proteina Search                Published          600       600          3       4.8              4.8
                 Protein-Hunter                      Published          600       600          3       0.3              0.3



Table A7: Local AF3 comparisons at varying sampling depths. The community benchmark used 200 attempts per
target (Table 2).

Baseline (local replication)            Designs            Pass (%)           Clusters (%)           Solved / targets                Origin
PPI backbone
RFD4-Proteina (local)                        1,152               15.7                   10.8                    21/24              Local (R)
PPI all-atom
RFD4-Proteina                                 288                16.7                   13.2                    15/24              Local (R)
PXDesign                                      288                 8.0                     —                      9/24              Local (R)
Proteina-Complexa                             288                 4.5                     —                      3/24              Local (R)
BoltzGen                                      288                 4.5                    2.8                     5/24              Local (R)
BindCraft (survivors† )                        59                 6.8                     —                      4/22              Local (R)
RFdiffusion3 (Nseq = 1‡ )                     288                 0.0                    0.0                     0/24              Local (R)
Ligand: strict
RFD4-Proteina (local)                        1,540               30.9                   23.4                    72/77              Local (R)
Ligand: DISCO
RFD4-Proteina (local)                        1,540               60.2                   42.1                    77/77              Local (R)
M-CSA enzymes
RFD4-Proteina (local)                        1,479               13.2                   12.3                    28/37              Local (R)
DNA: ﬁxed / unﬁxed
RFD4-Proteina (local, ﬁxed)                    96                 2.1                     —                      —/—               Local (R)
RFD4-Proteina (local, unﬁxed)                 960                 1.8                    1.6                      3/3              Local (R)

Sampling depth varied by task and method. Table 2 uses 200 designs per target. For RFD4-Proteina with all-atom target input, we
aligned target backbones and measured RMSD over all binder protein atoms, including side chains (Table A1). Of 288 designs, 48
passed (Table A74) and formed 38 clusters. Cluster counts for RFD4-Proteina, including 182 for M-CSA, use the same
lexicographically ordered partition of refolded chains as Table A8 (Foldseek −c 0.0).
† BindCraft yielded 4/59 passes (6.78%) among designs that survived internal ﬁltering on 22 targets, or 4/288 (1.39%) across all

attempted trajectories on 24 targets.
‡ The local RFdiffusion3 result (0/288) applies only to non-default sampling at N
                                                                                 seq = 1. The published conﬁguration yielded 3.6%
passes and 1.9% clusters at 200 attempts per target (Table A6).




                                                                   40

## Page 41

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team


Table A8: Foldseek rarefaction u(K ) for local comparisons and atomic motifs. Matched samples used −c 0.0 for
refolded chains and −c 0.8 for generated chains.

Benchmark (local)          Targets         K         No MPT u(K )             RFD4 (R) u(K )           Ratio (−c 0.0)      Gen (−c 0.8)
PPI backbone                    24         20        112.0 (23.3%)             61.6 (12.8%)         1.82× [1.58,2.11]             1.89×
PPI all-atom                    24         12         62.0 (21.5%)             38.0 (13.2%)                   1.63×               1.52×
Ligand: strict                  77         12        262.0 (28.4%)            236.9 (25.6%)         1.11× [1.04,1.17]             1.09×
Ligand: DISCO                   77         12        476.0 (51.5%)            430.4 (46.6%)         1.11× [1.06,1.15]             1.12×
M-CSA enzymes                   37         16         99.0 (16.7%)             75.6 (12.8%)         1.31× [1.12,1.52]             1.32×
Motif: indexed                  15         20         45.0 (15.0%)             48.0 (16.0%)                   0.94×               1.09×
Motif: unindexed                15         12         47.0 (26.1%)             37.7 (21.0%)         1.25× [1.11,1.42]             1.28×
DNA: unﬁxed                      3         50           3.0 (2.0%)               2.6 (1.7%)         1.15× [0.50,3.00]             1.15×
DNA: ﬁxed                        3         32           2.0 (2.1%)               2.0 (2.1%)                   1.00×               1.00×

For local comparisons (Table A7) and atomic motifs, we estimated the number of Foldseek clusters (TM-score ≥ 0.5) by exact
hypergeometric rarefaction at the largest common sample size per target (K). Columns 4–6 use refolded chains at −c 0.0.
RFD4-Proteina counts use the same −c 0.0 partition as in Table A7. Brackets give 95% Monte Carlo intervals over 500 draws. Column
7 repeats the comparison using generated chains (−c 0.8).



C AF3 results by target and chain length

C.1      Protein–protein interfaces

Tables A9–A13 report local pass counts and cluster yields. Tables A77 and A78 compare local counts
with those under the benchmark criteria (Table 2). Ligand criteria were identical in both analyses.

Table A9: Local PPI performance across 24 targets. BB and AA denote backbone and all-atom target inputs,
respectively.

                                        Backbone (BB)                                                   All-atom (AA)
Target                 Passes / n            Pass (%)           Yield (%)              Passes / n           Pass (%)          Yield (%)
PD-1                       26/200                 13.0                  6.5                31/200                15.5              10.0
IFNAR2                      3/200                  1.5                  1.5                 1/200                 0.5               0.5
CD45                       36/200                 18.0                 10.0                21/200                10.5               6.5
Claudin-1                  48/200                 24.0                 19.5                38/200                19.0              15.5
BBF14                      87/200                 43.5                 30.0                77/200                38.5              28.0
CrSAS6                    119/200                 59.5                 36.5                91/200                45.5              33.0
Der f 7                   115/200                 57.5                 26.0               101/200                50.5              27.0
Der f 21                  167/200                 83.5                 51.5               159/200                79.5              48.5
BetV1                      47/200                 23.5                 13.5                41/200                20.5              16.0
SpCas9                    117/200                 58.5                 42.0                93/200                46.5              36.0
CbAgo                      73/200                 36.5                 23.0                39/200                19.5              14.5
HER2 · AAV                  7/200                  3.5                  3.0                 6/200                 3.0               3.0
BHRF1                     173/200                 86.5                 37.5               161/200                80.5              43.5
SC2RBD                     49/200                 24.5                 13.5                39/200                19.5               8.0
TrkA                      119/200                 59.5                 12.5                98/200                49.0              14.0
H1                         54/200                 27.0                 10.0                82/200                41.0              13.0
VEGFA                      42/200                 21.0                 13.0                38/200                19.0              10.0
IL17A                      23/200                 11.5                  8.0                41/200                20.5              13.5
TNFalpha                    1/200                  0.5                  0.5                 2/200                 1.0               1.0
il2ra                       6/200                  3.0                  3.0                 7/200                 3.5               3.0
il7ra                      46/200                 23.0                  8.0                40/200                20.0               9.0
insulinr                   76/200                 38.0                 19.0                92/200                46.0              18.5
pdl1                       76/200                 38.0                 17.0                65/200                32.5              17.0
tie2                        2/200                  1.0                  1.0                 7/200                 3.5               1.5
Total                 1,512/4,800                 31.5                 16.9           1,370/4,800                28.5              16.3
For each target condition, Foldseek clustered all 200 generated chains (TM-score ≥ 0.5, −c 0.8). Yield is the number of clusters with at
least one local pass divided by all attempts. Table A3 compares clustering procedures.




                                                                  41

## Page 42

HyDeNovo-1.0 Technical Report                                                                       Hyra Team



C.2    Small-molecule ligands

The strict and DISCO tests each covered 15,400 designs across 65 single-ligand and 12 multi-ligand tasks.


Table A10: Pocket design with unﬁxed ligand coordinates. Each target contributed 200 attempts.

                                                                    Strict                       DISCO
 Ligand target                              Attempts    Passes    Pass (%)   Yield (%)   Pass (%)   Yield (%)
 6PPD-q                                          200        80        40.0       17.5        92.0        24.5
 ADP                                             200        53        26.5       15.0        67.0        31.0
 BODIPY                                          200        106       53.0       20.5        93.5        27.5
 Cu · Cu · ideal                                 200        78        39.0       18.5        48.0        19.5
 Cu · ideal                                      200        24        12.0         7.5       19.0        11.0
 DDT                                             200        19         9.5         6.5       96.5        25.0
 DFHBI                                           200        84        42.0       18.0        87.0        26.0
 DPA                                             200        79        39.5       13.0        97.0        20.5
 Fe4-S4 · ideal                                  200        146       73.0       29.5        82.5        30.5
 Mn · ideal                                      200        25        12.5       10.0        17.5        11.0
 N-acetyl-α-neuraminic acid                      200        29        14.5       12.0        58.0        31.0
 NAD                                             200         6         3.0         3.0       46.5        26.0
 NDI                                             200        122       61.0       18.0        96.5        22.5
 Ni · ideal                                      200        22        11.0         8.5       22.0        14.5
 PDI                                             200        123       61.5       17.0        95.0        21.5
 PFOA · PFOS                                     200         7         3.5         3.0       44.0        18.5
 PLP                                             200        46        23.0       14.0        73.0        32.0
 Rose Bengal                                     200        138       69.0       29.0        92.0        36.5
 UV-328                                          200        162       81.0       19.5        96.0        20.0
 Zn · ideal                                      200        32        16.0         9.0       22.5        10.5
 acetyl coenzyme A                               200        48        24.0       16.5        59.0        30.5
 aﬂatoxin B1                                     200        93        46.5       17.0        92.0        24.5
 apixaban                                        200        148       74.0       23.0        90.5        23.5
 benzo[a]pyrene                                  200        14         7.0         5.0       96.0        20.5
 β-D-mannopyranose                               200         1         0.5         0.5       53.0        24.0
 bilirubin                                       200         2         1.0         1.0       83.0        25.0
 biotin                                          200        61        30.5       18.0        79.0        31.5
 caffeine                                        200        30        15.0       10.5        90.0        34.0
 chloramphenicol                                 200        89        44.5       18.0        90.0        25.5
 cholesterol                                     200        100       50.0       16.0        95.0        23.5
 cholic acid                                     200        112       56.0       19.5        92.5        29.0
 coenzyme A                                      200        41        20.5       16.0        62.5        32.5
 coenzyme F420                                   200        54        27.0       20.0        42.0        27.0
 colchicine                                      200        109       54.5       20.0        89.0        25.0
 digoxigenin                                     200        32        16.0         9.5       90.5        30.5
 domoic acid                                     200        32        16.0         8.0       81.0        28.0
 dopamine                                        200        36        18.0       13.5        84.5        29.5
 erythromycin A                                  200        87        43.5       23.5        73.5        32.0
 estradiol                                       200        67        33.5       15.5        94.5        31.0
 Fe-AKG · ideal                                  200        34        17.0         8.0       84.0        29.5
 fentanyl                                        200        122       61.0       20.5        92.0        25.5
 ﬂavin mononucleotide                            200        136       68.0       33.5        84.0        39.0

                                                                                     Continued on next page


                                                       42

## Page 43

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team



   Table A10 continued
                                                                                    Strict                           DISCO
 Ligand target                                        Attempts       Passes      Pass (%)      Yield (%)     Pass (%)      Yield (%)

 ﬂavin mononucleotide · Fe2-S2 · ideal                       200         102           51.0          28.5          50.0          27.0
 ﬂavin mononucleotide · NAD                                  200           10           5.0           5.0          11.0           9.0
 ﬂavin mononucleotide · heme b                               200         106           53.0          21.5          74.5          27.5
 geosmin                                                     200            2           1.0           1.0          94.5          29.0
 heme b                                                      200           94          47.0          17.5          99.0          24.5
 heme b · Cu · ideal                                         200           49          24.5          15.5          51.0          17.5
 heme b · NAD                                                200           27          13.5           9.5          31.5          17.0
 heme b · PLP                                                200           82          41.0          20.5          79.5          26.5
 heme b · pyrroloquinoline quinone                           200           53          26.5          13.0          69.0          21.0
 heme b · thiamine diphosphate                               200           77          38.5          18.0          73.0          28.0
 histamine                                                   200           13           6.5           5.0          84.5          29.5
 methotrexate                                                200           99          49.5          26.0          80.0          32.5
 perﬂuorooctanoic acid                                       200           20          10.0           6.0          88.0          26.5
 phylloquinone                                               200           52          26.0          11.0          76.0          16.5
 pyrroloquinoline quinone                                    200           50          25.0          12.0          80.5          28.5
 pyrroloquinoline quinone · Cu · ideal                       200           74          37.0          21.5          53.5          28.0
 resazurin                                                   200           57          28.5          15.0          86.5          33.0
 retinal                                                     200           53          26.5          16.0          96.0          27.0
 rocuronium                                                  200         115           57.5          20.5          29.5          14.0
 s-adenosylmethionine                                        200           67          33.5          22.5          66.5          30.5
 s-adenosylmethionine · Fe2-S2 · ideal                       200           56          28.0          18.5          39.5          23.5
 saxitoxin                                                   200           20          10.0           9.0          69.0          34.0
 serotonin                                                   200           37          18.5          10.0          91.5          29.5
 tetrachlorodibenzodioxin                                    200           70          35.0          12.0          94.0          23.5
 tetrahydrofolate                                            200           53          26.5          13.0          74.5          29.0
 thiamine diphosphate                                        200           45          22.5          15.0          76.5          35.5
 thyroxine                                                   200         129           64.5          28.5          91.5          34.5
 ubiquinone-10                                               200            8           4.0           3.5          55.0          18.0
 ubiquinone-10 · ﬂavin mononucleotide                        200           25          12.5           9.0          27.0          16.0
 urea                                                        200           13           6.5           5.0          49.0          23.5
 uric acid                                                   200            5           2.5           2.0          86.5          31.5
 vitamin K1                                                  200           60          30.0           8.5          81.5          19.0
 vitamin B12                                                 200           56          28.0          19.5          62.5          29.0
 warfarin                                                    200           52          26.0          12.5          95.5          26.5
 xylazine                                                    200           88          44.0          14.0          90.5          24.0
 Total                                                    15,400        4,748          30.8          14.4          72.7          25.6



For each target condition, Foldseek clustered all 200 generated chains (TM-score ≥ 0.5, −c 0.8). Yield is the number of clusters with at
least one local pass divided by all attempts. Table A3 compares clustering procedures.




                                                                   43

## Page 44

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team



C.3     Catalytic enzyme scaffolding

The local criterion excludes designs with polymer–ligand clashes. The published criterion records
clashes separately (Table A78).

Table A11: Local catalytic-site results for 37 enzymes from the Mechanism and Catalytic Site Atlas (M-CSA).

Target                              Attempts                      Passes                       Pass (%)                      Yield (%)
M0040 · 13pk                               200                            9                           4.5                           4.0
M0050 · 1dbt                               200                            1                           0.5                           0.5
M0058 · 1cju                               200                            6                           3.0                           3.0
M0078 · 1al6                               200                            8                           4.0                           4.0
M0092 · 1dli                               200                            1                           0.5                           0.5
M0093 · 1dqa                               200                            4                           2.0                           2.0
M0096 · 1chm                               200                           1                           0.5                            0.5
M0097 · 1ctt                               200                          87                          43.5                           33.5
M0110 · 1c0p                               200                          30                          15.0                           13.5
M0129 · 1os7                               200                         123                          61.5                           46.5
M0151 · 1q0n                               200                          13                           6.5                            6.5
M0157 · 1qh5                               200                          29                          14.5                           12.0
M0179 · 1q3s                               200                          40                          20.0                           19.0
M0188 · 1xel                               200                           5                           2.5                            2.5
M0209 · 1lij                               200                          36                          18.0                           16.5
M0255 · 1mg5                               200                           0                           0.0                            0.0
M0315 · 1ey3                               200                          24                          12.0                           11.5
M0349 · 1e3v                               200                          57                          28.5                           22.5
M0365 · 1pfk                               200                           7                           3.5                            3.5
M0375 · 4ts9                               200                           1                           0.5                            0.5
M0500 · 1e3i                               200                          43                          21.5                           21.0
M0552 · 1fgh                               200                           1                           0.5                            0.5
M0555 · 1f8r                               200                          30                          15.0                           15.0
M0584 · 1ldm                               200                           3                           1.5                            1.5
M0630 · 1j79                               200                         126                          63.0                           46.5
M0636 · 1uaq                               200                         107                          53.5                           37.5
M0663 · 1rk2                               200                          16                           8.0                            7.0
M0664 · 2dhn                               200                          33                          16.5                           14.5
M0674 · 1uf7                               200                          26                          13.0                           12.5
M0710 · 1ra0                               200                          91                          45.5                           35.5
M0717 · 1x7d                               200                           9                           4.5                            4.5
M0732 · 1xs1                               200                           2                           1.0                            1.0
M0738 · 1o98                               200                          59                          29.5                           28.0
M0739 · 1knp                               200                          25                          12.5                           12.0
M0870 · 1oh9                               200                          16                           8.0                            8.0
M0904 · 1qgx                               200                           7                           3.5                            3.5
M0907 · 1rbl                               200                          32                          16.0                           16.0
Total                                   7,400                        1,108                          15.0                           12.6
For each target condition, Foldseek clustered all 200 generated chains (TM-score ≥ 0.5, −c 0.8). Yield is the number of clusters with at
least one local pass divided by all attempts. Table A3 compares clustering procedures.




                                                                  44

## Page 45

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team



C.4     Atomic motifs and duplex DNA

The 15 motif conditions span 12 PDB structures, including two variants of 1QJG and three scaffold lengths
for 7MRX. Indexed scaffolding ﬁxes motif positions along the chain. Unindexed scaffolding leaves these
positions unconstrained. We compared sequence-only and ﬁxed-structure DNA inputs across 3 targets.

Table A12: Atomic motif scaffolding with ﬁxed or unconstrained residue indices.

Motif (HyDeNovo-1.0)         Indexed k/n         Pass (%)       Clusters (%)        Unindexed k/n         Pass (%)        Clusters (%)
1BCF                                 20/20           100.0                 5.0                 10/12            83.3               16.7
1PRW                                 12/20            60.0                 5.0                  7/12            58.3               16.7
1QJG                                 13/20            65.0                40.0                  4/12            33.3               33.3
1QJG · native                        16/20            80.0                45.0                  8/12            66.7               66.7
1YCR                                 17/20            85.0                45.0                 11/12            91.7               66.7
2KL8                                 11/20            55.0                 5.0                  3/12            25.0                 8.3
3IXT                                 14/20            70.0                20.0                  5/12            41.7               41.7
4JHW                                   0/20            0.0                 0.0                  0/12             0.0                 0.0
4ZYP                                 11/20            55.0                15.0                  8/12            66.7               58.3
5TPN                                   8/20           40.0                10.0                  8/12            66.7               50.0
5YUI                                 10/20            50.0                25.0                  3/12            25.0               25.0
6VW1                                   6/20           30.0                 5.0                  1/12             8.3                 8.3
7MRX · 128                           10/20            50.0                45.0                  6/12            50.0               50.0
7MRX · 60                              3/20           15.0                10.0                  3/12            25.0                 8.3
7MRX · 85                              9/20           45.0                 5.0                  3/12            25.0               25.0
Total                             160/300             53.3                18.7               80/180             44.4               31.7



Table A13: Local duplex-DNA results by target.

DNA target                     Conditioning                  Attempts             Passes               Pass (%)              Yield (%)
7m5w                     Unﬁxed (sequence)                        200                    9                    4.5                   2.0
7n5u                     Unﬁxed (sequence)                        200                    5                    2.5                   2.5
7rte                     Unﬁxed (sequence)                        200                    4                    2.0                   1.5
Total                              Unﬁxed                         600                   18                    3.0                   2.0
7m5w                            Fixed context                     200                    2                    1.0                   0.5
7n5u                            Fixed context                     200                    3                    1.5                   1.0
7rte                            Fixed context                     200                    6                    3.0                   2.0
Total                                   Fixed                     600                   11                    1.8                   1.2
For each target condition, Foldseek clustered all 200 generated chains (TM-score ≥ 0.5, −c 0.8). Yield is the number of clusters with at
least one local pass divided by all attempts. Table A3 compares clustering procedures.




                                                                  45

## Page 46

HyDeNovo-1.0 Technical Report                                                                                        Hyra Team



C.5    Monomer pass rates by chain length

We assessed monomers of 8 lengths from 100 to 800 residues. A pass required AF3 backbone RMSD
≤ 1.5 Å. Clustering used a Foldseek TM-score threshold of 0.5. The local RFD4-Proteina evaluation
used 40 designs at six lengths and 24 at two. Table A4 gives each length equal weight.

Table A14: Monomer refolding by chain length for HyDeNovo-1.0, No MPT and three reference methods.

Residues        Designs         Hits       ≤ 1.5 Å (%)       Clusters        Yield (%)        Median RMSD (Å)          ≤ 2 Å (%)
HyDeNovo-1.0
100                    24         22              91.7              10            41.7                     0.286             95.8
150                    24         23              95.8              15            62.5                     0.290            100.0
250                    24         16              66.7              16            66.7                     0.329             66.7
400                    24         13              54.2              13            54.2                     1.005             54.2
500                    24         16              66.7              16            66.7                     0.344             70.8
600                    24         19              79.2              19            79.2                     0.324             79.2
700                    24         13              54.2              13            54.2                     0.616             54.2
800                    24         13              54.2              13            54.2                     0.648             54.2
No MPT
100                    24         23              95.8              12            50.0                     0.311             95.8
150                    24         23              95.8              16            66.7                     0.310             95.8
250                    24         21              87.5              20            83.3                     0.440             87.5
400                    24         17              70.8              17            70.8                     0.562             70.8
500                    24         16              66.7              16            66.7                     0.636             66.7
600                    24         16              66.7              16            66.7                     0.749             66.7
700                    24         19              79.2              19            79.2                     1.027             79.2
800                    24         14              58.3              14            58.3                     1.428             58.3
RFD4-Proteina
100                    40         35              87.5              15            37.5                     0.460             90.0
150                    40         30              75.0              18            45.0                     0.670             75.0
250                    40         30              75.0              27            67.5                     0.780             82.5
400                    40         29              72.5              29            72.5                     0.640             72.5
500                    40         26              65.0              26            65.0                     0.850             67.5
600                    40         29              72.5              29            72.5                     0.980             77.5
700                    24          8              33.3               8            33.3                    23.140             33.3
800                    24          1               4.2               1             4.2                    31.530              4.2
BoltzGen
100                    24         16              66.7               8            33.3                     0.690             70.8
150                    24         12              50.0               3            12.5                     1.350             54.2
250                    24          8              33.3               2             8.3                    12.760             37.5
400                    24          8              33.3               1             4.2                     2.600             41.7
500                    24          1               4.2               1             4.2                    25.670              4.2
600                    24          0               0.0               0             0.0                    29.530              0.0
700                    24          0               0.0               0             0.0                    40.230              0.0
800                    24          0               0.0               0             0.0                    39.920              0.0
RFdiffusion3‡
100                    24         15              62.5              14            58.3                     0.870             66.7
150                    24          9              37.5               9            37.5                     7.690             37.5
250                    24          0               0.0               0             0.0                    15.260              0.0
400                    24          0               0.0               0             0.0                    22.560              0.0
500                    24          0               0.0               0             0.0                    27.360              0.0
600                    24          0               0.0               0             0.0                    30.230              0.0
700                    24          0               0.0               0             0.0                    31.080              0.0
800                    24          0               0.0               0             0.0                    33.200              0.0
‡ In the local RFdiffusion3 evaluation, we tested one sequence per backbone and 24 designs per length. Of 192 monomers, 24 passed,

all at 100 or 150 residues. Table A7 reports the separate local PPI test.
A hit requires backbone RMSD ≤ 1.5 Å (Table A15). Of 192 HyDeNovo-1.0 designs, 135 met this threshold and 138 were within 2 Å.
For HyDeNovo-1.0 and No MPT, Foldseek clustered passing AF3 refolds by length, with no minimum coverage. Yield is the cluster
count divided by the number of designs.




                                                               46

## Page 47

HyDeNovo-1.0 Technical Report                                                                                                Hyra Team


Table A15: Monomer pass rates, Wilson intervals and mean times for generation and AF3 evaluation.

                       HyDeNovo-1.0                             No MPT                     HyDeNovo-1.0 (s)               No MPT (s)

Residues         Passes            % [95% CI]       Passes                 % [95% CI]      Gen.             AF3          Gen.        AF3

100                22/24       91.7 [74.2, 97.7]      23/24          95.8 [79.8, 99.3]     7.12             7.39         7.32        8.10
150                23/24       95.8 [79.8, 99.3]      23/24          95.8 [79.8, 99.3]     7.29             7.32         7.67        9.28
250                16/24       66.7 [46.7, 82.0]      21/24          87.5 [69.0, 95.7]    12.62             7.59        12.70        9.81
400                13/24       54.2 [35.1, 72.1]      17/24          70.8 [50.8, 85.1]    27.53            11.12        27.40       13.28
500                16/24       66.7 [46.7, 82.0]      16/24          66.7 [46.7, 82.0]    42.95            12.23        42.71       14.28
600                19/24       79.2 [59.5, 90.8]      16/24          66.7 [46.7, 82.0]    62.93            22.10        62.26       22.72
700                13/24       54.2 [35.1, 72.1]      19/24          79.2 [59.5, 90.8]    93.73            23.01        92.60       23.76
800                13/24       54.2 [35.1, 72.1]      14/24          58.3 [38.8, 75.5]   123.42            36.05       121.90       36.40

Wilson intervals refer to pass rates. Gen. and AF3 give mean times per attempt for generation and refolding, respectively.


Beyond the shared AF3 length range, Boltz-2 evaluated 16 designs of 1,000 residues generated without
MPT. Among them, 31.25% were within 2 Å RMSD and 81.25% reached scTM ≥ 0.8. All 4 selected
examples of 1,200 residues reached the same scTM threshold.

C.6    Temporal holdout

Each group contributed six designs per target. The later subset retained 52 of 60 targets. Both protein
criteria scored the same designs, as did both ligand criteria.

Table A16: AF3 pass rates, target coverage and cluster yields on the temporal holdout.

                                                   HyDeNovo-1.0                                            No MPT
Endpoint            Attempts       Passes      Rate (%)    Clusters (%)            Hit   Passes    Rate (%)        Clusters (%)        Hit
All targets     PPI, 19 Feb–31 Dec 2025      Ligands, 12 Feb 2025–9 Sep 2026
PPI backbone               180          82         45.6         70 (38.9)       20/30        78          43.3         72 (40.0)     20/30
PPI all atoms              180          80         44.4         68 (37.8)       20/30        76          42.2         71 (39.4)     20/30
Ligand strict              180          51         28.3         47 (26.1)       20/30        40          22.2         38 (21.1)     18/30
Ligand DISCO               180         137         76.1        121 (67.2)       27/30       129          71.7        107 (59.4)     26/30
Released from 1 July 2025 PPI, 2 Jul–31 Dec 2025 Ligands, 27 Aug 2025–9 Sep 2026
PPI backbone               150          63         42.0         53 (35.3)       16/25        61          40.7         56 (37.3)     16/25
PPI all atoms              150          62         41.3         52 (34.7)       16/25        59          39.3         55 (36.7)     16/25
Ligand strict              162          49         30.2         45 (27.8)       18/27        40          24.7         38 (23.5)     18/27
Ligand DISCO               162         121         74.7        105 (64.8)       24/27       114          70.4         95 (58.6)     23/27

                                                              HyDeNovo-1.0                            No MPT
Ligand panel          Denominator              n       Strict (%)           DISCO (%)       Strict (%)          DISCO (%)         Targets
Full                  Supported              162              31.5                84.6            24.7                79.6             27
Full                  Scored                 161              31.7                85.1            24.8                80.1             27
From July             Supported              144              34.0                84.0            27.8                79.2             24
From July             Scored                 143              34.3                84.6            28.0                79.7             24
Coverage. Hit counts targets with at least one pass. The upper panel includes all attempts. The lower panel gives rates ﬁrst for 27
ligands in the 2024 Chemical Component Dictionary (24 from July), then for eligible designs with complete scores. One excluded
ligand had six ineligible HyDeNovo-1.0 AF3 outputs. One additional design per group contained an unknown residue. These two
designs involved different targets, leaving 160 of 180 target–replicate pairs scored in both groups.
Clusters. Counts include clusters with at least one pass. Parentheses give the yield per 100 attempts. Foldseek clustered AF3
predictions within each target (−c 0.0). Clustering generated structures instead (−c 0.8) yielded 74, 72, 50 and 129 clusters for
HyDeNovo-1.0 in the full panel and 56, 55, 48 and 113 in the July subset, in row order.
Pretraining similarity was < 30% sequence identity for proteins (MMseqs2) and < 0.50 Morgan Tanimoto similarity for ligands (RDKit).
The panel includes 5 proteins and 3 ligands from February–June 2025 and 20 ligands from 2026.




                                                                      47

## Page 48

HyDeNovo-1.0 Technical Report                                                               Hyra Team



C.7     Protein interfaces excluded from preference alignment

The 180 designs span 30 protein targets included in pretraining but withheld from preference alignment.
These targets were absent from the temporal panel (Table A16).

Table A17: Pass rates and structural clusters by protein target.

Target (HyDeNovo-1.0)                Attempts                Passes     Pass (%)          Clusters (%)
5new                                         6                     4        66.7                  66.7
6nt9                                         6                     2        33.3                  33.3
2a5y                                         6                     0         0.0                   0.0
6v6a                                         6                     0         0.0                   0.0
7deg                                         6                     0         0.0                   0.0
6qlf                                         6                     0         0.0                   0.0
7kil                                         6                     6       100.0                  83.3
3b8e                                         6                     0         0.0                   0.0
5aa5                                         6                     0         0.0                   0.0
4dbg                                         6                     2        33.3                  33.3
4wia                                         6                     0         0.0                   0.0
6ire                                         6                     0         0.0                   0.0
6wmr                                         6                     1        16.7                  16.7
4a8x                                         6                     1        16.7                  16.7
7jzx                                         6                     2        33.3                  33.3
8bcw                                         6                     1        16.7                  16.7
8pt2                                         6                     0         0.0                   0.0
3l9q                                         6                     1        16.7                  16.7
1e9g                                         6                     0         0.0                   0.0
4u7t                                         6                     5        83.3                  83.3
5x1e                                         6                     3        50.0                  50.0
5l9w                                         6                     0         0.0                   0.0
1dgw                                         6                     5        83.3                  66.7
2cu3                                         6                     5        83.3                  83.3
1xgs                                         6                     0         0.0                   0.0
1owf                                         6                     6       100.0                 100.0
6lbu                                         6                     5        83.3                  83.3
5vn4                                         6                     2        33.3                  33.3
8d09                                         6                     6       100.0                 100.0
5ixm                                         6                     0         0.0                   0.0
Total                                      180                     57       31.7                  30.6




                                                        48

## Page 49

HyDeNovo-1.0 Technical Report                                                                                            Hyra Team



C.8     Ligands excluded from preference alignment

We assessed 180 designs for 30 ligands included in pretraining but withheld from preference alignment.
Table 4 gives the target coverage of each comparator.

Table A18: Strict and DISCO outcomes by ligand.

                                                      Strict                                              DISCO
Ligand          Attempts           Passes          Pass (%)           Yield (%)         Passes           Pass (%)          Yield (%)
5jl                      6                0               0.0                0.0               5              83.3               66.7
q2h                      6                0               0.0                0.0               5              83.3               50.0
2tg                      6                3              50.0              50.0                5              83.3               83.3
3iq                      6                0               0.0                0.0               6             100.0               66.7
ipd                      6                1              16.7              16.7                3              50.0               50.0
ton                      6                1              16.7              16.7                6             100.0               83.3
m8k                      6                2              33.3              33.3                5              83.3               66.7
si9                      6                1              16.7              16.7                2              33.3               33.3
zz3                      6                3              50.0              50.0                5              83.3               83.3
s4w                      6                3              50.0              50.0                4              66.7               66.7
s1v                      6                1              16.7              16.7                6             100.0               83.3
373                      6                6            100.0               66.7                6             100.0               66.7
sji                      6                4              66.7              66.7                6             100.0               83.3
d71                      6                3              50.0              50.0                5              83.3               83.3
34w                      6                3              50.0              50.0                5              83.3               83.3
jpg                      6                3              50.0              50.0                5              83.3               66.7
edf                      6                2              33.3              33.3                3              50.0               50.0
yuk                      6                4              66.7              66.7                6             100.0               83.3
h7m                      6                3              50.0              50.0                6             100.0             100.0
f6q                      6                4              66.7              33.3                6             100.0               66.7
0qq                      6                4              66.7              66.7                6             100.0             100.0
3m2                      6                2              33.3              33.3                5              83.3               83.3
tl1                      6                0               0.0                0.0               5              83.3               83.3
3ce                      6                3              50.0              50.0                6             100.0             100.0
u9e                      6                5              83.3              83.3                6             100.0             100.0
9g7                      6                3              50.0              50.0                4              66.7               66.7
dwf                      6                5              83.3              83.3                5              83.3               83.3
3zb                      6                6            100.0              100.0                6             100.0             100.0
iqb                      6                2              33.3              33.3                4              66.7               66.7
nfj                      6                1              16.7              16.7                4              66.7               66.7
Total                  180              78               43.3              41.1              151              83.9               75.6
Yield is the number of clusters per 100 attempts. Foldseek clustering of generated chains at coverage 0.8 gave 74 clusters under the
strict criterion and 136 under DISCO. Clustering the AF3 refolds with no minimum coverage gave 128 DISCO clusters (71.1%).




                                                                 49

## Page 50

HyDeNovo-1.0 Technical Report                                                                                         Hyra Team



D      Prompt adherence and nanobody diagnostics

Across 4 suites (300 designs), we assessed agreement with prompts for secondary structure (SS), relative
solvent accessibility (RASA), interchain contacts and centroid position. For centroids we measured mean
absolute error (Å). The nanobody CDR benchmark covered 40 pairs of 10 antigens and 4 VHH scaffolds.
Table A20 reports the strict criterion and auxiliary thresholds separately.

Table A19: Adherence to the same geometric prompts by HyDeNovo-1.0 and RFD4-Proteina.

Prompt                                          Endpoint             n per model          HyDeNovo-1.0             RFD4-Proteina

2O5N, spatial SS                         SS accuracy (%)                      16                    82.18                    91.43
2O5N, training-derived SS                SS accuracy (%)                      16                    83.59                    84.94
3WZS, SS + sequence                      SS accuracy (%)                      16                    79.46                    89.80
3WZS, training-derived SS                SS accuracy (%)                      16                    85.06                    87.70
6E7S, unconditioned                      SS accuracy (%)                      16                    69.61                    66.58
IAI, buried                                    Buried (%)                     20                    93.64                    98.49
IAI, exposed                                 Exposed (%)                      20                    60.00                    61.37
IAI, mixed                                     Buried (%)                     20                    80.83                    88.61
IAI, mixed                                   Exposed (%)                      20                    60.67                    59.33
Cholesterol, hydrophobic                 Hydrophobic (%)                      20                    37.96                    37.41
SAM, hydrogen bonds                     H-bond donor (%)                      20                    66.67                    73.33
SAM, hydrogen bonds                  H-bond acceptor (%)                      20                    37.50                    62.50
SAM, cation–aromatic                 Cation–aromatic (%)                      20                     0.00                    13.33
SAM, aromatic stacking              Aromatic stacking (%)                     20                    37.22                    70.00
SAM, salt bridge                           Salt bridge (%)                    20                    70.00                    80.00
Vitamin B12, metal site                     Not quantiﬁed                     20                       —                         —
Heme + NAD, two chains                  Centroid MAE (Å)                      20                     9.98                       6.35
Heme, single chain                      Centroid MAE (Å)                      20                     6.83                       6.05

For both mixed accessibility and hydrogen bonding, two measurements refer to the same 20 attempts per prompt. The four suites
comprise 80, 60, 120 and 40 unique attempts per model, respectively.



Table A20: Nanobody CDR redesign under the strict criterion and auxiliary thresholds.

Criterion                                        HyDeNovo-1.0                           No MPT                    RFD4-Proteina
Strict joint criterion                             0/160 (0.0%)                     0/160 (0.0%)                     0/240 (0.0%)
Relaxed joint criterion                            5/160 (3.1%)                     0/160 (0.0%)                                 —
Minimum ipAE ≤ 5 Å                                14/160 (8.8%)                    10/160 (6.3%)                     4/240 (1.7%)
Overall ipTM ≥ 50                                18/160 (11.3%)                     8/160 (5.0%)                     4/240 (1.7%)
Chain-pair ipTM ≥ 50                             17/160 (10.6%)                     7/160 (4.4%)                                 —
Binder backbone RMSD ≤ 2 Å                        15/160 (9.4%)                     1/160 (0.6%)                     6/240 (2.5%)

The strict criterion requires both minimum interface predicted aligned error (ipAE) ≤ 2 Å and target-aligned binder-atom RMSD ≤ 2 Å
(Table A1). The relaxed criterion changes only the ipAE limit to 5 Å. Subsequent rows show separate diagnostics. The denominator
includes all attempts, including two HyDeNovo-1.0 designs with unknown residues and no backbone score. The local reference reports
a single ipTM measure. Dashes indicate unreported counts.




                                                                50

## Page 51

HyDeNovo-1.0 Technical Report                                                                                        Hyra Team


Table A21: Nanobody CDR results by antigen and VHH scaffold (10 antigens, 4 scaffolds, 40 pairs).

Antigen              VHH scaffold           Attempts per condition             HyDeNovo-1.0 passes                No MPT passes
8RMY                 caplacizumab                                     4                                0                      0
8RMY                 ozoralizumab                                     4                                0                      0
8RMY                 vobarilizumab                                    4                                0                      0
8RMY                 h-NbBCII10                                       4                                0                      0
8ROR                 caplacizumab                                     4                                0                      0
8ROR                 ozoralizumab                                     4                                0                      0
8ROR                 vobarilizumab                                    4                                0                      0
8ROR                 h-NbBCII10                                       4                                0                      0
8S72                 caplacizumab                                     4                                0                      0
8S72                 ozoralizumab                                     4                                0                      0
8S72                 vobarilizumab                                    4                                0                      0
8S72                 h-NbBCII10                                       4                                0                      0
8TMG                 caplacizumab                                     4                                0                      0
8TMG                 ozoralizumab                                     4                                0                      0
8TMG                 vobarilizumab                                    4                                0                      0
8TMG                 h-NbBCII10                                       4                                0                      0
8W5I                 caplacizumab                                     4                                0                      0
8W5I                 ozoralizumab                                     4                                0                      0
8W5I                 vobarilizumab                                    4                                0                      0
8W5I                 h-NbBCII10                                       4                                0                      0
8W5O                 caplacizumab                                     4                                0                      0
8W5O                 ozoralizumab                                     4                                0                      0
8W5O                 vobarilizumab                                    4                                0                      0
8W5O                 h-NbBCII10                                       4                                0                      0
9CQ8                 caplacizumab                                     4                                0                      0
9CQ8                 ozoralizumab                                     4                                0                      0
9CQ8                 vobarilizumab                                    4                                0                      0
9CQ8                 h-NbBCII10                                       4                                0                      0
9DLF                 caplacizumab                                     4                                0                      0
9DLF                 ozoralizumab                                     4                                0                      0
9DLF                 vobarilizumab                                    4                                0                      0
9DLF                 h-NbBCII10                                       4                                0                      0
9DM7                 caplacizumab                                     4                                0                      0
9DM7                 ozoralizumab                                     4                                0                      0
9DM7                 vobarilizumab                                    4                                0                      0
9DM7                 h-NbBCII10                                       4                                0                      0
9FYT                 caplacizumab                                     4                                0                      0
9FYT                 ozoralizumab                                     4                                0                      0
9FYT                 vobarilizumab                                    4                                0                      0
9FYT                 h-NbBCII10                                       4                                0                      0
All 40 pairs                                                         160                               0                      0
Each attempt covered CDR1–3. The strict pass rate was 0% for every antigen–scaffold pair under both conditions.




                                                                51

## Page 52

HyDeNovo-1.0 Technical Report                                                                                      Hyra Team



E    Alignment, physical diagnostics and candidate selection

We assessed the effects of decoder calibration and preference alignment on structural agreement,
HyFF-andante energies and forces, sequence likelihood under HyInv-2.0-Pro and HyPLM-MoE-3B, and
functional predictions (Tables A22–A25). We compared methods by task using paired pass rates (Ta-
ble A4) and by chain length for monomers (Table A14). The MPT comparison includes RFD4-Proteina
High as a reference (Table A79).

Evaluation design. The 11 conditions covered no alignment, standard or extended alignment and,
where available, decoder calibration alone. Each included up to 48 monomers, 32 protein interfaces, 16
ligand pockets and 24 duplex-DNA designs. For nine conditions, we also assessed function on 256 PDB
structures. We chose the standard schedule based on structural agreement, heavy-atom forces, inter-
action energies, sequence likelihood and functional Fmax . As learning rate, warm-up and loss weights
varied with duration, the comparison cannot isolate the effect of training time.

Physical diagnostics. Before refolding, we added protons to the generated structures with Open Babel
at pH 7.4, keeping heavy atoms ﬁxed. For protein complexes with more than 1,400 heavy atoms, we
retained partner residues within 11.0 Å of binder heavy atoms. We excluded complexes with more
than 4,000 atoms in total. HyFF-presto relaxed only hydrogens for 20 steps (maximum step 0.05 Å).
HyFF-andante (OMol25) provided the 95th percentile of conservative heavy-atom forces in eV/Å across
the complex and within 5.0 Å of the interface. For neutral or weakly charged small-molecule complexes,
we also calculated the rigid-geometry interaction energy ∆Ebind = E AB − E A − EB in kcal/mol.

Table A22: Structural agreement and physical diagnostics across training conditions.

Training condition              Monomer            PPI dual           Ligand         DNA              ∆Ebind         Force P95

No alignment                          75.0             21.9             50.0         29.2             −95.47             3.9411
Decoder calibration only                —                —              62.5         41.7          −107.46                      —
Standard                              93.8             28.1             75.0         62.5             −96.85             3.3054
Extended alignment                    93.8             25.0             81.3         54.2              82.40        15871.2187

Success rates are percentages on the complementary Boltz-2, AlphaFold2 and Protenix alignment panels. Dashes indicate missing
measurements. We report ∆Ebind in kcal/mol and unrelaxed heavy-atom force P95 in eV/Å.



Table A23: Compatibility of generated sequences and structures. Lower HyInv negative log-likelihood and
HyPLM perplexity indicate stronger agreement.

Training condition                     PPI NLL                 PPI PPL                 Ligand NLL                  Ligand PPL

No alignment                             1.1983                    5.7057                    0.8150                      3.9039
Decoder calibration only                     —                         —                     0.8889                      4.9761
Standard                                 1.2554                    4.8263                    0.8233                      4.8830
Extended alignment                       1.9468                    7.3820                    0.9495                      5.0089




                                                              52

## Page 53

HyDeNovo-1.0 Technical Report                                                                                            Hyra Team


Table A24: Zero-shot functional Fmax across training conditions.

Training condition              GO MF              GO BP               GO CC                EC             InterPro                All

No alignment                    0.7691             0.7171              0.7755            0.8080              0.8159            0.7346
Standard                        0.7883             0.7388              0.7835            0.8281              0.8219            0.7482
Extended alignment              0.7396             0.6645              0.7239            0.7757              0.7459            0.6532



Table A25: Contact detection with the partner present. Values are AUROCs for 3 site classes.

Training condition                        PPI interface                         Ligand pocket                       Nucleic-acid site

No alignment                                     0.9994                                0.9998                                  0.9992
Standard                                         0.9993                                0.9997                                  0.9993
Extended alignment                               0.9989                                0.9996                                  0.9987



For 8 protein targets and the SM-64 ligand pool, we compared rankings from Boltz-2, AF2-IG and Pro-
tenix with sequence and physical ﬁlters, reciprocal-rank fusion (RRF) and hard physical thresholds (Ta-
bles A26–A29). Table A27 separates the effects of alignment and decoder choice.

Table A26: Two-predictor consensus pass rates by candidate pool size K.

Selector                                          K=1                  K=2                K=4                 K=8              K = 16

Protenix                                  28.63± 13.24        30.38± 12.66         27.47± 11.77       25.87± 10.38        25.00± 0.00
Protenix + sequence + physics RRF         28.63± 13.24        29.13± 13.12         26.75± 12.43       22.48± 10.53        25.00± 0.00
Boltz-2                                   28.63± 13.24        42.03± 13.27         54.57± 11.91        63.25± 9.15        62.50± 0.00
AlphaFold2                                28.63± 13.24        40.95± 13.25         52.30± 12.54       58.75± 10.17        56.63± 6.24
Boltz-2 + AlphaFold2 RRF                  28.63± 13.24        41.40± 13.29         57.13± 11.79        70.23± 7.25        75.00± 0.00

Values are means ± s.d. in percentage points over 500 subsamples of size K from 16 candidates per target. Consensus scoring
reused Boltz-2 and AlphaFold2. At K = 16, only random tie-breaking for AlphaFold2 produced variation. Tables A28 and A29 include
comparisons with separate predictors for ranking and evaluation.



Table A27: Matched 3 × 2 comparison of three Flow-DPO schedules and two decoders with AF3.

Flow trunk                          Bio-VA-VAE decoder              PPI pass        Ligand strict      Ligand DISCO        Raw clash

No alignment                                     Standard        7/48 (14.6%)        8/48 (16.7%)       22/48 (45.8%)        0.0296%
No alignment                                    Calibrated       7/48 (14.6%)        8/48 (16.7%)       22/48 (45.8%)        0.0253%
Short alignment (100 updates)                    Standard      14/48 (29.2%)       13/48 (27.1%)        30/48 (62.5%)        0.0280%
Short alignment (100 updates)                   Calibrated     15/48 (31.3%)       13/48 (27.1%)        29/48 (60.4%)        0.0170%
Standard (200 updates)                           Standard      15/48 (31.3%)       19/48 (39.6%)        36/48 (75.0%)        0.0068%
Standard (200 updates)                          Calibrated     13/48 (27.1%)       19/48 (39.6%)        36/48 (75.0%)        0.0076%

All six conditions used identical seeds and sampling budgets for eight protein and eight ligand targets. Six designs per target gave 48
protein and 48 ligand designs per condition and 576 AF3 predictions overall. Raw clash denotes the mean fraction of heavy atoms with
a contact below 1.5 Å before refolding. With 200 alignment updates, decoder calibration changed the protein pass count from 15/48 to
13/48 and the clash fraction from 0.0068% to 0.0076%. Ligand pass counts were unchanged.




                                                                  53

## Page 54

HyDeNovo-1.0 Technical Report                                                                                                Hyra Team


Table A28: Physical ﬁlters and continuous rank fusion. Held-out predictors evaluated PPI-128. SM-64 used
Protenix and physical criteria for both selection and evaluation.

Selector                                               AF2 (%)           B2 / Strict (%)        Dual / Joint (%)          Phys. valid (%)

PPI-128: Held-out AlphaFold2 judge (Protocol A, K=16)
Boltz-2 only                                               75.0                    87.5                      62.5                  100.00
Boltz-2 + hard physical gate                               75.0                    87.5                      62.5                  100.00
Boltz-2 + Protenix + seq + phys (cont. RRF)                37.5                    75.0                      37.5                  100.00

PPI-128: Held-out Boltz-2 judge (Protocol B, K=16)
AF2-IG only                                                75.0                    68.7                      56.2                  100.00
AF2-IG + hard physical gate                                75.0                    68.7                      56.2                  100.00
AF2-IG + Protenix + seq + phys (cont. RRF)                 87.5                    50.0                      50.0                  100.00

SM-64: Within-pool Protenix/physics selection (4 ligands, K=4; descriptive)
Protenix only                                                —                     97.9                      88.6                    90.65
Protenix + hard physical gate                                —                     96.5                      96.5                    99.95
Protenix + HyFF (cont. RRF)                                  —                     95.5                      92.8                    97.22

The physical ﬁlter required 0 heavy-atom clashes (< 1.5 Å), minimum interchain heavy-atom distance ≥ 2.0 Å, sequence entropy ≥ 1.8,
HyFF Fp95 ≤ 5.0 eV/Å, interface Fp95 ≤ 10.0 eV/Å and, for ligands, an attractive interaction (∆Ebind ≤ 0). Only steric and entropy criteria
applied to 5/128 PPI-128 complexes lacking HyFF scores (> 4,000 atoms). We ranked by structural conﬁdence, retaining the top
candidate if none passed. On PPI-128 (K = 16, 1,000 tie-breaking draws), the top candidates were clash-free. Filtering did not change
the selections. With AF2-IG held out, the pass rate was 75.0% with ﬁltering and 37.5% with continuous RRF. The descriptive SM-64
comparison used Protenix and physical criteria for 4 ligands (FAD, IAI, OQO and SAM, 16 designs per ligand). Strict Protenix criteria
were ipTM ≥ 70, min ipAE ≤ 5 Å, taRMSD ≤ 2 Å. Selection and evaluation used the same predictor over 1,000 draws of K = 4 (0.05%
fallback).



Table A29: Mean pass rates when different predictors rank and evaluate candidates.

Selector                                                  K=1                K=2               K=4               K=8               K = 16

AlphaFold2 judge
Boltz-2                                                    37.60             48.53             59.95             69.05               75.00
Protenix                                                   37.60             39.50             36.23             33.90               31.18
HyInv                                                      37.60             37.48             38.17             40.27               37.50
Boltz-2 + Protenix RRF                                     37.60             41.85             46.85             59.15               75.00
Boltz-2 + Protenix + sequence + physics                    37.60             44.30             40.65             41.50               37.50

Boltz-2 judge
AlphaFold2                                                 46.37             51.42             58.33             65.08               69.13
Protenix                                                   46.37             49.18             48.03             44.40               37.50
AlphaFold2 + Protenix RRF                                  46.37             50.72             51.42             56.33               62.50
AlphaFold2 + Protenix + sequence + physics                 46.37             50.15             49.50             50.98               50.00

Different predictors ranked and evaluated candidates across 500 subsamples. At K = 16, random tie-breaking for AlphaFold2 accounts
for small differences from Table A28 (500 versus 1,000 draws). Boltz-2 pass rates were 69.13% and 68.72%, respectively.




                                                                    54

## Page 55

HyDeNovo-1.0 Technical Report                                                                                           Hyra Team



F Functional prediction and guidance

We evaluated functional predictions and three of the 4 site channels on an internal panel of 256 PDB
structures. The external panel included 256 complexes deposited after 2024 with less than 30% sequence
identity to pretraining proteins. Coordinate preprocessing with a 600-token limit excluded 16 complexes.
Of the remaining 240, 187 had functional annotations. We compared intact complexes with the same
structures after partner removal. For decoy complexes, we scored contacts at both the original and
decoy sites. The expanded panel includes all 256 complexes. For 12 functional prompts, we compared
model probabilities with Foldseek retrieval.

Table A30: FuncHead operating points by ontology on the internal panel.

Labels                              Structures                Fmax             Precision              Recall             Threshold
GO molecular function                       249             0.7883                 0.8542             0.7318                    0.55
GO biological process                       197             0.7388                 0.8102             0.6790                    0.50
GO cellular component                       196             0.7835                 0.8474             0.7286                    0.55
Enzyme Commission                           184             0.8281                 0.8514             0.8061                    0.40
InterPro                                    213             0.8219                 0.8936             0.7609                    0.40
All functional classes                      256             0.7482                 0.8142             0.6921                    0.55



Table A31: SiteHead sample sizes and positive fractions. The table includes the channel excluded from
evaluation.

Site channel                                  Residues                        Positive (%)                                  AUROC
PPI interface                                     44,663                              30.47                                  0.9993
Ligand pocket                                     50,206                              13.80                                  0.9997
Nucleic-acid site                                  3,570                              12.83                                  0.9993
Metal / catalytic (ch. 4)                             —                                  —                        Not benchmarked
The internal panel comprises 256 structures with partners present and includes homologues of pretraining proteins. The benchmark
excluded channel 4 of 4, which tracks metal and catalytic contacts during training. Table A32 reports held-out tests after partner
removal.


Table A32: SiteHead performance on 240 of 256 held-out complexes (τ = 0.0 and τ = 1.0).

SiteHead condition                          PPI AUROC / AUPRC                Lig. AUROC / AUPRC                NA AUROC / AUPRC

Deterministic posterior mean (τ = 0.0; lnz (µ) ⊙ memit )
Intact complex                                     0.9999 / 0.9991                  0.9999 / 0.9983                  0.9997 / 0.9954
Distance rule (intact complex)                     1.0000 / 0.9999                  1.0000 / 0.9996                  1.0000 / 0.9987
Partner removed                                    0.4593 / 0.1155                  0.5823 / 0.0780                  0.7099 / 0.1781
Decoy partner (vs. true site)                      0.4499 / 0.1139                  0.6027 / 0.0801                  0.6408 / 0.1245
Decoy partner (vs. decoy contact)                  0.9909 / 0.9643                  0.8682 / 0.4789                  0.8303 / 0.2242

Stochastic latent sampling (τ = 1.0)
Intact complex                                     0.9999 / 0.9991                  0.9999 / 0.9983                  0.9997 / 0.9953
Partner removed                                    0.4569 / 0.1147                  0.5809 / 0.0777                  0.6940 / 0.1672
Decoy partner (vs. true site)                      0.4498 / 0.1141                  0.6026 / 0.0798                  0.6310 / 0.1194
Decoy partner (vs. decoy contact)                  0.9912 / 0.9647                  0.8662 / 0.4759                  0.8382 / 0.2236

The standard panel includes 240 of 256 complexes deposited after 2024 with less than 30% sequence identity to pretraining proteins.
Sixteen complexes were excluded during preprocessing of coordinates. Tables A65 and A66 compare the standard and expanded
panels.
Site classes overlap. The 195 protein complexes contained 6,786 positive residues among 52,409 (12.95%). The 136 ligand
complexes contained 2,225 among 36,875 (6.03%) and the 33 nucleic-acid complexes contained 750 among 9,464 (7.92%). The
corresponding decoy-contact counts were 834, 499 and 155. Euclidean scores were identical under both encoding conditions. Partner
removal retains the bound conformation of the protein.




                                                                 55

## Page 56

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table A33: Zero-shot FuncHead Fmax and the training-frequency prior on 187 annotated complexes (τ = 0.0 and
τ = 1.0).

Ontology (post-2024 <30% ID)         PDBs        τ = 0 Intact    τ = 0 Removed         τ = 1 Intact      τ = 1 Removed        Prior Fmax

GO molecular function                   117           0.5287               0.5098           0.5130                0.5012         0.3192
GO biological process                    77           0.3697               0.3971           0.3711                0.4006         0.2571
GO cellular component                    82           0.5042               0.5186           0.5125                0.5014         0.4715
Enzyme Commission                        56           0.5663               0.5213           0.5677                0.5392         0.3339
InterPro                                 85           0.6463               0.6943           0.6691                0.6753         0.0743
All functional classes                  187           0.3896               0.4075           0.3811                0.3957         0.2047

We compared FuncHead with the training-frequency prior on 187 annotated structures from the 240/256 post-2024 complexes
evaluated (< 30% sequence identity). We measured zero-shot Fmax on intact complexes and after partner removal using posterior
means (τ = 0.0) or stochastic samples (τ = 1.0).
FuncHead exceeded the prior in every ontology. With partners removed at τ = 0.0, scores were 0.6943 versus 0.0743 for InterPro and
0.4075 versus 0.2047 overall. Scores remained below those on the internal panel, which overlaps pretraining data (Table A30).



Table A34: Structural similarity after functional guidance, assessed by Foldseek (3Di+AA and TM-align).

CFG w            Int. mean           Int. med.           3Di Top-10           TM Top-10               Best qTM          On / Off-target

0.0                 0.0316              0.0234                  0.0%                20.8%                0.366             20.8% / 13.5%
1.5                 0.0506              0.0202                  1.0%                10.4%                0.343             10.4% / 13.0%
2.5                 0.0512              0.0228                  0.0%                14.6%                0.359             14.6% / 11.3%

We compared ProDiT probabilities before decoding with Foldseek retrieval against 56,858 annotated PDB70/SIFTS structures (3Di+AA
and TM-align, TM-score cutoff 0.50). Each guidance scale covered 96 designs across 12 terms. The mean probability rose, but the
median fell from 0.0234 to 0.0228. Only 3/12 terms reached 0.1.
The top-ten TM-align hit rate fell from 20.8% to 14.6% (p = 0.233). Top-ten 3Di rates were 0.0%, 1.0% and 0.0% at w = 0.0, 1.5 and 2.5,
respectively (p = 1.000). Neither analysis detected enrichment.



Table A35: Mean probability of each requested term in the unconditioned readout, by guidance strength.

Term                                                                                                       w = 0.0 w = 1.5 w = 2.5
               Function

GO:0005524 ATP binding                                                                                      0.0225    0.0255     0.0285
GO:0003677 DNA binding                                                                                      0.0496    0.1555     0.1121
GO:0008270 zinc ion binding                                                                                 0.0476    0.1072     0.1303
GO:0020037 heme binding                                                                                     0.0073    0.0076     0.0097
GO:0004672 protein kinase activity                                                                          0.0120    0.0172     0.0169
GO:0016491 oxidoreductase activity                                                                          0.0397    0.0511     0.0578
GO:0003723 RNA binding                                                                                      0.0237    0.0281     0.0369
GO:0005509 calcium ion binding                                                                              0.1018    0.0943     0.1011
GO:0004252 serine-type endopeptidase activity                                                               0.0046    0.0070     0.0092
GO:0005515 protein binding                                                                                  0.0581    0.0896     0.0887
EC:2.7.11.1    non-speciﬁc serine/threonine protein kinase                                                  0.0110    0.0218     0.0223
EC:1.1.1.1     alcohol dehydrogenase                                                                        0.0016    0.0020     0.0015



G      Bio-VA-VAE holdout reconstruction and precision sensitivity

The tokenizer holdout comprised 640 complexes (165,920 tokens and 1,460,084 heavy atoms) spanning
5 polymer classes. We compared an unaligned tokenizer (400,000 steps), an aligned BF16 tokenizer
trained from scratch (200,000 steps) and two quantization-aware variants. W8A8 added 10,000 steps
(10.24 million presentations) and W4A16 added 12,000 steps (12.29 million presentations).
Table A36 compares posterior-mean errors at BF16 and four other precisions. Tables A37–A39 cover
decoder calibration, single-device latency and masking of unknown residues at inference.




                                                                  56

## Page 57

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table A36: Reconstruction errors across 5 polymer classes and ﬁve numerical precisions.

                                    Unaligned               BF16 aligned                QAT-W8A8                 QAT-W4A16

Polymer class     Tokens      RMSD (Å)     Seq. (%)      RMSD (Å)       Seq. (%)   RMSD (Å)     Seq. (%)     RMSD (Å)     Seq. (%)

All classes       165,920         0.093         99.75        0.104         99.78       0.105        99.77        0.170        99.78
AA                154,844         0.085         99.75        0.092         99.76       0.092        99.76        0.161        99.77
NCAA                  198         0.195       100.00         0.156       100.00        0.157       100.00        0.194       100.00
Glycan                229         0.066       100.00         0.056       100.00        0.058       100.00        0.122       100.00
DNA                  6,108        0.143         99.79        0.172       100.00        0.173       100.00        0.225       100.00
RNA                  4,541        0.114         99.78        0.130         99.91       0.133        99.91        0.197        99.91


Precision              All          AA          NCAA          Glycan           DNA          RNA          Seq. (%)         Atom (%)

Unaligned
BF16                 0.093        0.085          0.195          0.066         0.143        0.114            99.75             99.90
FP8-E4M3             0.135        0.131          0.214          0.087         0.165        0.139            99.75             99.90
INT8-W8A8            0.134        0.130          0.204          0.088         0.162        0.137            99.75             99.90
INT4-W4A16           0.330        0.338          0.349          0.242         0.295        0.268            99.73             99.90
INT4-W4A8            0.351        0.361          0.352          0.251         0.307        0.280            99.71             99.90

BF16 aligned
BF16                 0.104        0.092          0.156          0.056         0.172        0.130            99.78             99.90
FP8-E4M3             0.140        0.133          0.168          0.077         0.187        0.152            99.77             99.90
INT8-W8A8            0.115        0.104          0.163          0.069         0.180        0.139            99.78             99.90
INT4-W4A16           0.218        0.214          0.206          0.131         0.252        0.224            99.77             99.90
INT4-W4A8            0.227        0.224          0.210          0.137         0.258        0.231            99.77             99.90

QAT-W8A8
BF16                 0.105        0.092          0.157          0.058         0.173        0.133            99.77             99.90
FP8-E4M3             0.136        0.128          0.167          0.074         0.187        0.151            99.77             99.90
INT8-W8A8            0.110        0.098          0.160          0.062         0.178        0.137            99.77             99.90
INT4-W4A16           0.187        0.177          0.209          0.114         0.252        0.216            99.77             99.90
INT4-W4A8            0.192        0.182          0.210          0.119         0.255        0.219            99.77             99.90

QAT-W4A16
BF16                 0.170        0.161          0.194          0.122         0.225        0.197            99.78             99.90
FP8-E4M3             0.197        0.192          0.201          0.133         0.237        0.212            99.78             99.90
INT8-W8A8            0.175        0.167          0.196          0.126         0.229        0.200            99.78             99.90
INT4-W4A16           0.112        0.101          0.162          0.064         0.179        0.138            99.78             99.90
INT4-W4A8            0.120        0.109          0.165          0.072         0.185        0.144            99.78             99.90

The upper panel compares BF16 reconstruction across polymer classes and the lower panel compares inference precisions. We report
heavy-atom RMSD (Å) at the posterior mean (τ = 0) across all ﬁve classes (165,920 of 165,920 tokens). Non-polymer ligands bypass
the 32-dimensional representation of Bio-VA-VAE and retain their original atomic coordinates, contributing zero reconstruction loss.
ESM2-650M supervised protein tokens only. The shared 32-dimensional representation, Boltz-2 supervision of all tokens and unequal
training durations (400k versus 200k updates) limit attribution of changes in nucleic-acid RMSD. RMSD changed by −19.7% for
noncanonical amino acids and −14.0% for glycans. Sequence recovery increased from 99.79% to 100.00% for DNA and from 99.78%
to 99.91% for RNA. Quantization covered 272 of 278 linear layers (99.2% of parameters). Tables A37 and A38 report decoder
calibration and inference latency.




                                                                57

## Page 58

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table A37: Reconstruction after decoder calibration across 5 polymer classes in 640 complexes.

Calibrated decoder                All            AA          NCAA           Glycan            DNA            RNA          Seq. (%)

BF16 (τ = 1.0)                 0.1188         0.1080        0.1742          0.0881          0.1841         0.1406             99.76
BF16 (τ = 0.0)                 0.1058         0.0929        0.1658          0.0605          0.1761         0.1347             99.77
INT8-W8A8 (τ = 1.0)            0.1230         0.1123        0.1775          0.0914          0.1881         0.1438             99.76
INT8-W8A8 (τ = 0.0)            0.1105         0.0980        0.1689          0.0642          0.1805         0.1389             99.77

We evaluated Bio-VA-VAE after decoder calibration on 640 held-out complexes (165,920 tokens, 1,460,084 heavy atoms). Of 32 latent
dimensions, 32 were active. Signal accounted for 86.1% of posterior variance. The table gives heavy-atom RMSD (Å) by class and
overall for stochastic (τ = 1) and posterior-mean (τ = 0) decoding.
Relative to the W8A8-trained tokenizer (Table 1), calibration changed aggregate posterior-mean RMSD from 0.1045 to 0.1058 Å in
BF16 and from 0.1100 to 0.1105 Å in W8A8. DNA errors rose from 0.173 to 0.1761 Å and from 0.178 to 0.1805 Å, respectively. RNA
errors rose from 0.133 to 0.1347 Å and from 0.137 to 0.1389 Å. Table A38 reports decoder latency.



Table A38: Bio-VA-VAE decoder latency with BF16 and simulated W8A8 in eager PyTorch.

Length (L)        Reference BF16 (ms)          Calibrated BF16 (ms)          Simulated W8A8 (ms)           W8A8 / calibrated BF16

100                                29.93                        21.86                         59.44                          2.72×
200                                29.49                        21.85                         59.66                          2.73×
400                                23.39                        23.13                         61.08                          2.64×
600                                24.40                        24.26                         62.75                          2.59×
800                                25.70                        25.52                         64.19                          2.52×

We report median Bio-VA-VAE decoding time over 15 calls on one device after three warm-up calls (batch size one, eager PyTorch,
BF16 autocast). The reference decoder was uncalibrated. Simulated W8A8 used BF16 matrix multiplication with rounding and
clamping across 272 of 278 linear layers (255,197,184 of 257,174,161 parameters, 99.23%, group size 128, minimum dimension 64).
Latency was 2.52–2.73 times that of calibrated BF16.
The difference between BF16 timings at L = 100–200 diminished at L = 400–800, consistent with clock and cache warm-up. Decoding
(∼ 22–26 ms in BF16) accounted for little of the time required for 60 ﬂow steps (Table A42).



Table A39: Masking unknown residues in the 147-token vocabulary.

Check                          Standard Masked
                                                    Interpretation
Vocabulary size                         147    147 21 amino acid, 5 RNA, 5 DNA, 100 noncanonical amino acid and 13 glycan
                                                   tokens, plus one each for mask, atom and generic unknown.
Excluded non-protein tokens             126    126 All tokens outside the protein group were already excluded at protein
                                                   positions.
Allowed protein tokens                  21      20 The additional exclusion concerns UNK (index 21) within the amino acid
                                                   group. The corresponding RNA and DNA symbols are N and DN.
UNK emissions in stress test       2,048         0 The inference-only test used a +100 logit perturbation. The mask preceded
                                                   the ﬁnal argmax operation. Training was unchanged.
UNK rejections                          79      — One all-atom PPI attempt, 28 ligand attempts across 19 targets and 50
                                                  M-CSA attempts across 27 targets.
Across 33,600 attempts per condition, unknown-residue rejections before AF3 fell by 48%, from 151 without MPT to 79 for
HyDeNovo-1.0. Neither condition had a rejection for backbone PPI or duplex DNA. The stress test is independent of the benchmark.
Tables 2 and A2 retain all 79 attempts as failures.




                                                                58

## Page 59

HyDeNovo-1.0 Technical Report                                                                                        Hyra Team



H       Architecture, training schedule and data

Flow training comprised 20,000 updates for architecture selection and 322,000 for pretraining and con-
text extension (342,000 total). During pretraining and context extension, the 640-token context accounted
for 0.62% of updates, 0.32% of presentations and 0.78% of padded tokens. Standard preference align-
ment preceded 350 multimodal updates (Supplementary Section N.1).

Table A40: Architecture and numerical precision of the tokenizer and ﬂow generator.

Component
                                Speciﬁcation
Flow generator                  213.8 M (213,784,564) parameters in 14 alternating blocks
Representation widths           ds = 768, d p = 384, dc = 256
Alternating pair modules        7 full pair updates (even), 7 bidirectional row/column read-ins (odd)
Pair updates and conditioning TriMul-Out/In (384 → 256), hybrid write, SwiGLU, condition modulation, 2 prompt skips
Auxiliary and functional heads 40 distogram bins, 5,120 function classes, 4 site channels (PPI, ligand, NA, metal/catalytic)
Molecular tokenizer             Bio-VA-VAE, 257.2 M (257,174,161) parameters in 699 tensors
Encoder and decoder             12 + 12 layers, d = 768, 12 heads, 32-D latents, 147 molecular types
Total model size                471.0 M parameters
Tokenizer training              200,000 BF16 steps, 204.8 M presentations
Tokenizer QAT                   W8A8, 10,000 steps. W4A16, 12,000 steps, 99.2% parameter coverage
Context length (tokens)         256 → 384 → 512 → 640
Flow precision                  BF16 with FP8 E4M3 stochastic-rounding QAT
Standard alignment              200 updates (learning rate 1.0 × 10−5 , β = 1.5, αRPO = 0.12, see Table A44)
Decoder calibration             INT8 W8A8, 136 linear layers, 10,000 updates, 10,240,000 presentations
Encoder invariance              347 tensors, maximum absolute change 0
Reconstruction and inference    0.1188 Å BF16 (τ = 1.0, 99.76% sequence recovery, W8A8 0.1230 Å, BF16 τ = 0 0.1058 Å) on
                                640-complex holdout, 60 ﬂow steps



Table A41: Updates and example counts for ﬂow training, decoder calibration and alignment.

Training component                                                        Updates                                  Presentations
Flow pretraining, distogram weight 1.0                                     140,000                                    71,680,000
Flow pretraining, distogram weight 6.0                                     160,000                                    81,920,000
Context extension to 384 tokens                                             15,000                                      3,840,000
Context extension to 512 tokens                                               5,000                                     1,280,000
Context extension to 640 tokens with FP8                                      2,000                                      512,000
INT8 decoder calibration                                                    10,000                                    10,240,000
Preference alignment, full series                                                 300                                      76,800
Extended preference alignment                                                 1,000                                      256,000
Presentations include repeated examples. The standard schedule used the ﬁrst 200 of 300 alignment updates (51,200 pairs). We
evaluated the extended schedule separately. Table A44 gives the corresponding batch sizes and learning rates.



Table A42: Single-device inference time and memory by chain length. Timings exclude refolding.

Residues                Batch              Flow steps                s / design              Designs / min              Peak GiB
100                         4                       60                   2.187                          27.43                  2.625
150                         4                       60                   4.275                          14.04                  3.126
200                         4                       60                   6.917                           8.67                  3.838
250                         4                       60                  10.478                           5.73                  4.746
400                         4                       60                  25.681                           2.34                  8.659
500                         4                       60                  41.023                           1.46              12.275
600                         4                       60                  60.483                           0.99              16.705
800                         2                       60                 121.416                           0.49              15.080
1,000                       2                       60                 191.370                           0.31              22.302




                                                                59

## Page 60

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table A43: Optimizers, objectives and conditioning during training.

Component
                           Training settings

GroupedMuon (matrices) Decoupled weight decay 0.1, momentum 0.95 (Nesterov), 5 Newton–Schulz steps (3.4445, −4.7750,
                                                                        √
                       2.0315), ϵ = 10−7 . AdamW RMS-matching ratio 0.2 max(shape). 16 exclusion patterns (factories,
                       output heads, read-ins, norms, functional heads)
Adam (other parameters) β = (0.9, 0.999), ϵ = 10−8 , weight decay 0.0, PyTorch foreach mode. L2 gradient clipping 1.0 per
                        optimizer
Replicates and recycling 4 replicates and exploration k = 4 selective gradient (best noise draw) during pretraining and context
                         extension. Preference alignment used k = 1. Recycling probability 0.5, Poisson λ = 3.0, clipped [1, 9],
                         gradient on last recycle
Time and noise             Cα 0.02 Unif(0, 1) + 0.98 Beta(1.9, 1.0), zero-COM noise, scale 0.2. Latent vectors
                           0.20 Unif(0, 1) + 0.80 Beta(1.0, 1.5). Chirality noise alignment enabled, translation disabled
Flow and auxiliary losses Cα and latent v-MSE 1.0 each (weighted 1/((1 − t)2 + 10−5 )), non-standard or unindexed tokens 2.5,
                          signed volume 2.5, detached sequence & insertion 1.0. Distogram 1.0 then 6.0 (pretraining and context
                          extension, 40 bins, 0.25–2.25 nm, interface 4.0, far 0.25). FuncHead 0.25 (ASL BCE, γneg = 2.0, clip
                          0.05). SiteHead 0.15 (4-ch BCE, pos. weight 4.0). SNR 0.25 + 0.75 t2bb
CFG dropout                0.50 full drop (unconditioned), 0.25 partial keep (1.. min(4, max(2, m/2))), 0.25 full conditioning. A
                           single draw per example was shared across k = 4
Context extension, FP8     Simulated FP8 E4M3 (maximum 448.0, row-wise activations, per-output-channel weights), unbiased
                           stochastic rounding + STE, RTNE rounding over ﬁnal 10% (step 1,800/2,000). Exact layer coverage was
                           unavailable
Decoder calibration        Frozen encoder. INT8-W8A8 SR on 136 decoder layers (RTNE cooldown at step 9,000). KL 0.0,
                           alignment off, struct L2 / seq / atom presence 1.0 each. Latent augmentation p = 0.50, τ ∈ [1.0, 1.35],
                           σiso ≤ 0.08
Extended alignment         Sigmoid loss, ndraws = 1, frozen BF16 reference, β = 2.0, αRPO = 0.25, seq. α = 1.0, zdist
                           α = 0.05 × 1.0, func/site α = 0.0, label smoothing 0.0, traj. align prob. 0.70, jitter 0.03. Standard and
                           extended schedules differ in duration (200 vs. 1,000 updates), LR (1.0 × 10−5 vs. 1.5 × 10−5 ), warm-up
                           (30 vs. 50), β (1.5 vs. 2.0) and αRPO (0.12 vs. 0.25)



Table A44: Batch sizes, learning rates and update schedules.

Component                    Tokens      Batch      Updates      Examples         Peak LR       Warm-up       Schedule / EMA        Dist.

Tokenizer BF16                   256      1,024      200,000         204.8M      1.4 × 10−4       500/500        Cosine / 0.999        —
Tokenizer W8A8                   256      1,024       10,000            10.2M    3.0 × 10−5             —      Constant / 0.999        —

Architecture                     256        512       20,000            10.2M    1.0 × 10−4     100/1,000      Constant / 0.999       1.0
Flow pretraining                 256        512      140,000            71.7M    1.0 × 10−4     100/1,000      Constant / 0.999       1.0
Flow pretraining                 256        512      160,000            81.9M    1.0 × 10−4     100/1,000      Constant / 0.999       6.0
Context extension                384        256       15,000             3.8M    5.0 × 10−5       100/300      Constant / 0.999       6.0
Context extension                512        256        5,000             1.3M    3.0 × 10−5       100/200      Constant / 0.999       6.0
Context extension (FP8)          640        256        2,000             0.5M    2.0 × 10−5        50/100      Constant / 0.999       6.0

Calibration                      256      1,024       10,000            10.2M    3.0 × 10−5       300/300        Cosine / 0.999        —
Standard alignment               512        256          200            51.2k    1.0 × 10−5         30/30         Constant / —       0.05
Extended alignment               512        256        1,000         256.0k      1.5 × 10−5         50/50       Constant / 0.99      0.05

Batch denotes global batch size. Examples includes repeated presentations and counts pairs for preference alignment. We compared
two variants after 20,000 updates each. One used triangular multiplication for all seven pair updates and the other used axial mixing for
four of the seven. Dist. denotes the distogram weight. At 384 tokens, each update considered 1,024 noise candidates. Calibration
preceded preference alignment, which used paired designs and a frozen reference at 512 tokens.
LR denotes the learning rate and EMA the exponential moving average coefﬁcient. A dash for the alignment EMA indicates an
unreported coefﬁcient. Warm-up counts are updates for GroupedMuon and Adam, respectively. After warm-up, the learning rate stayed
constant except for cosine decay in BF16 tokenizer training (from update 160,000 to 10% of peak) and decoder calibration (from
update 2,000 to 3.0 × 10−6 ). Random seeds were 145 for ﬂow and preference alignment, 43 for BF16 tokenizer training and 44 for
tokenizer QAT and decoder calibration.
Standard alignment used the ﬁrst 200 updates. Learning rates at updates 10, 20 and 30 were 3.67 × 10−6 , 7.0 × 10−6 and 1.0 × 10−5 ,
respectively. The reported values of β = 1.5 and αRPO = 0.12 come from the training speciﬁcation and lack independent veriﬁcation.




                                                                   60

## Page 61

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table A45: Sampling weights during pretraining, context extension and decoder calibration.

Dataset source                                        Origin      Flow pretraining (%)   Context extension (%)      Calibration (%)

AFDB monomers                                       Synthetic                    66.5                      15.0                14.0
TED dimers                                          Synthetic                      5.0                       —                   —
Nucleic-acid complexes (ESMFold2)                   Synthetic                      1.3                       6.0               12.0
OMol structures                                     Synthetic                      1.0                       —                   —
RNA monomers                                        Synthetic                      1.0                       2.0               10.0
Antibody interfaces (ESMFold2 distillation)         Synthetic                      1.0                       —                   —
TCR interfaces (AF2 distillation)                   Synthetic                      0.5                       —                   —
CPSEA (AFDB)                                        Synthetic                      0.5                       —                   —
PDB interfaces                                  Experimental                     15.5                      50.0                22.0
PLINDER (cutoff 2024-05-25)                     Experimental                       4.5                     10.0                12.0
PDB DNA interfaces                              Experimental                       1.0                       8.0               12.0
Antibody interfaces (PDB)                       Experimental                       1.2                       6.0                 3.0
TCR interfaces (PDB)                            Experimental                       0.5                       3.0                 1.0
CPSEA (PDB)                                     Experimental                       0.5                       —                   2.0
PDB post-translational modiﬁcations             Experimental                       —                         —                   6.0
PDB glycans                                     Experimental                       —                         —                   6.0

Subtotal by origin
Synthetic / distilled total                         Synthetic                    76.8                      23.0                36.0
Experimental PDB + PLINDER total                Experimental                     23.2                      77.0                64.0

Sampling weights sum to 100% for each training component. Flow pretraining used 14 sources, context extension 8 and decoder
calibration 11. PDB structures were deposited before 1 January 2024 and had a resolution below 9.0 Å. The PLINDER cut-off was 25
May 2024. Synthetic or distilled examples contributed 76.8% of ﬂow pretraining, including 66.5% from AFDB monomers. The share of
experimental structures rose from 23.2% during ﬂow pretraining to 77.0% during context extension.



Table A46: Sources and sampling frequencies of preference pairs.

Modality                            Pool      Weight (%)        Pairs      Draws in 200 updates               Mean draws per pair

On-policy samples after context extension (c = 640, 545 pairs from 498 structures, 72.0% weight)
Monomer                       On-policy             22.0          94                     11,264                              119.8×
Duplex DNA                    On-policy             18.0         102                      9,216                               90.4×
PPI                           On-policy             16.0         135                      8,192                               60.7×
Small molecule                On-policy             12.0         151                      6,144                               40.7×
M-CSA enzyme                  On-policy              4.0          63                      2,048                               32.5×
On-policy subtotal            On-policy             72.0         545                     36,864                               67.6×

Curated off-policy samples (28.0% weight, 6,877 source targets)
PPI                           Off-policy            14.0         n/a∗                     7,168                                 n/a∗
Small molecule                Off-policy            10.0         n/a∗                     5,120                                 n/a∗
M-CSA enzyme                  Off-policy             4.0         n/a∗                     2,048                                 n/a∗
Off-policy subtotal           Off-policy            28.0         n/a∗                    14,336                                 n/a∗

Standard preference alignment used 51,200 draws (256 pairs per update for 200 updates), weighted by inverse cluster size. Sampling
weights were 72.0% for on-policy pairs and 28.0% for curated pairs. The fraction of pairs with AF3 scores is unknown. The extended
schedule (1,000 updates, 256,000 draws) sampled each on-policy pair 338.2 times on average (599.1 times for monomers).
∗ The number of curated pairs was unavailable. Of 6,877 source targets, we used 6,220 for generation and held out 657. The

corresponding counts were 2,057/232 protein interfaces, 3,174/326 small molecules and 989/99 catalytic sites.
Preferred on-policy designs were clash-free with a Cα bond validity fraction ≥ 0.98 and sequence entropy ≥ 2.05. Monomers (Boltz-2),
scRMSD ≤ 1.35 Å, pLDDT ≥ 80, rejected designs ≥ 2.2 Å, margin ≥ 0.8. DNA (Protenix), ipTM ≥ 55, bRMSD ≤ 2.5, margin ≥ 10.
SM/M-CSA (Protenix), ipTM ≥ 75, ipAE ≤ 2.5, bRMSD ≤ 2.0, margin ∆score ≥ 12. PPI (Boltz-2 and AF2-IG), cons. ipTM ≥ 60 (or min
≥ 50), bRMSD ≤ 2.5, margin ≥ 15. Curated pairs met quality and sequence diversity criteria and shared a target and generator.




                                                                   61

## Page 62

HyDeNovo-1.0 Technical Report                                                                                             Hyra Team



I Target concentration, structural quality, novelty and naturalness

A high mean pass rate can reﬂect broad success or a concentration of passes on a few targets. Ta-
ble A47 distinguishes these patterns under the local criteria. Structural and sequence analyses cover
HyDeNovo-1.0 (Table A72) and the ablation without MPT (Tables A48–A52).

Table A47: Distribution of local pass rates and concentration of passes by target.

Cohort (T)                             Passes / n    Mean      Median          Q1–Q3      IQR     Zero           Top 3           Top 4
HyDeNovo-1.0, local criteria (200 attempts per target condition)
PPI backbone (24)                    1,512/4,800       31.5       24.3      12.6–47.0     34.4       0    459 (30.4%)     578 (38.2%)
PPI all-atom (24)                    1,370/4,800       28.5       20.3      14.3–45.6     31.4       0    421 (30.7%)     519 (37.9%)
SM-77 strict (77)                   4,748/15,400       30.8       26.5      14.5–44.5     30.0       0     456 (9.6%)     594 (12.5%)
SM-77 DISCO (77)                   11,202/15,400       72.7       81.0      58.0–91.5     33.5       0     585 (5.2%)      778 (6.9%)
M-CSA enzymes (37)                   1,108/7,400       15.0        8.0       2.5–18.0     15.5       1    356 (32.1%)     447 (40.3%)
DNA unﬁxed (3)                            18/600        3.0        2.5        2.3–3.5      1.3       0    18 (100.0%)              —
DNA ﬁxed (3)                              11/600        1.8        1.5        1.3–2.3      1.0       0    11 (100.0%)              —
HyDeNovo-1.0, auxiliary evaluation
Motif indexed (15)                       160/300       53.3       55.0     42.5–67.5      25.0       1     53 (33.1%)       67 (41.9%)
Motif unindexed (15)                      80/180       44.4       41.7     25.0–66.7      41.7       1     29 (36.3%)       37 (46.3%)
RL-holdout PPI (30)                       57/180       31.7       16.7      0.0–62.5      62.5      13     18 (31.6%)       23 (40.4%)
RL-holdout SM strict (30)                 78/180       43.3       50.0     16.7–62.5      45.8       4     17 (21.8%)       22 (28.2%)
RL-holdout SM DISCO (30)                 151/180       83.9       83.3    83.3–100.0      16.7       0     18 (11.9%)       24 (15.9%)
HyDeNovo-1.0, temporal holdout (six attempts per target)
PPI all atoms (30)                        80/180       44.4       41.7      0.0–79.2      79.2      10     18 (22.5%)       24 (30.0%)
PPI all atoms, July subset (25)           62/150       41.3       33.3      0.0–66.7      66.7       9     18 (29.0%)       24 (38.7%)
SM strict, all (30)                       51/180       28.3       16.7      0.0–45.8      45.8      10     16 (31.4%)       20 (39.2%)
SM strict, from July (27)                 49/162       30.2       16.7      0.0–50.0      50.0       9     16 (32.7%)       20 (40.8%)
SM DISCO, all (30)                       137/180       76.1       83.3    70.8–100.0      29.2       3     18 (13.1%)       24 (17.5%)
SM DISCO, from July (27)                 121/162       74.7       83.3    66.7–100.0      33.3       3     18 (14.9%)       24 (19.8%)
No MPT, temporal holdout (six attempts per target)
PPI all atoms (30)                        76/180       42.2       50.0       0.0–66.7     66.7      10     18 (23.7%)       24 (31.6%)
PPI all atoms, July subset (25)           59/150       39.3       50.0       0.0–66.7     66.7       9     18 (30.5%)       23 (39.0%)
SM strict, all (30)                       40/180       22.2       16.7       0.0–33.3     33.3      12     11 (27.5%)       14 (35.0%)
SM strict, from July (27)                 40/162       24.7       16.7       0.0–41.7     41.7       9     11 (27.5%)       14 (35.0%)
SM DISCO, all (30)                       129/180       71.7       83.3      66.7–95.8     29.2       4     18 (14.0%)       24 (18.6%)
SM DISCO, from July (27)                 114/162       70.4       83.3      66.7–91.7     25.0       4     18 (15.8%)       24 (21.1%)
T counts targets or motif conditions. Means, medians and quartiles describe target pass rates (%). We calculated the interquartile
range (IQR, percentage points) from linearly interpolated quartiles before rounding. Zero counts targets without a pass. The last two
columns give the number and share of passes from the top three or four targets.
Protein interfaces. BHRF1 (173), Der f 21 (167), CrSAS6 (119) and TrkA (119) accounted for 578 of 1,512 backbone passes (38.2%).
The same four accounted for 509 of 1,370 all-atom passes (37.2%). In the all-atom ranking, BHRF1 (161), Der f 21 (159), Der f 7 (101)
and TrkA (98) contributed 519 passes (37.9%). SpCas9 ranked ﬁfth (93/200, 46.5%).
M-CSA. Three targets, 1j79 (126), 1os7 (123) and 1uaq (107), contributed 356 of 1,108 passes (32.1%). Six of 37 targets fell below
1%. No design passed for 1mg5, and one passed for each of 1dbt, 1dli, 1chm, 4ts9 and 1fgh (0.5%). With 1xs1 (1.0%), seven targets
had pass rates of 1% or less.
SM-77. Of 15,400 attempts, 4,496 passed both criteria, 252 passed only the strict criterion and 6,706 passed only DISCO. Rates below
are given in the order strict, DISCO. The strict pass rate was higher for rocuronium (57.5% versus 29.5%) and FMN with Fe2-S2
(51.0% versus 50.0%). The strict pass rate was lower for geosmin (1.0% versus 94.5%), DDT (9.5% versus 96.5%), benzo[a]pyrene
(7.0% versus 96.0%) and β-D-mannopyranose (0.5% versus 53.0%).
Temporal holdout. The July subset includes targets released from 1 July 2025. Both ligand endpoints retain the six unscored attempts
for each of three unsupported ligands (Table A16).




                                                                  62

## Page 63

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table A48: Geometry, secondary structure and interface contacts before and after AF3 refolding.

a   Clashes and bond geometry
                                         Clash-free designs (%)                  Error (Å)          Designs without defects (%)

Cohort                      n       Binder        Interface        Ligand             C–N        No breaks               No cis bonds

PPI BB gen                600          84.5             94.0              —          0.037               99.3                       99.8
PPI BB ref                600          98.7             96.2              —          0.005               98.5                       99.8

PPI AA gen                600          89.2             94.0              —          0.037               99.3                      100.0
PPI AA ref                600          99.0             96.0              —          0.005               97.5                      100.0

SM-77 gen                 600          78.3             96.2             99.3        0.030             100.0                       100.0
SM-77 ref                 600          97.8             96.2             98.5        0.005               98.8                       99.8

M-CSA gen                 600          84.0             89.2             98.2        0.031               99.7                      100.0
M-CSA ref                 600          91.7             76.7             96.8        0.005               97.3                      100.0

DNA ﬁxed, gen              11          72.7             54.6              —          0.036             100.0                       100.0
DNA ﬁxed, ref              11          90.9             27.3              —          0.005             100.0                       100.0

DNA unﬁxed, gen            13          53.9             92.3              —          0.032             100.0                       100.0
DNA unﬁxed, ref            13          84.6             46.2              —          0.005             100.0                       100.0


b   Backbone conformation and interface contacts
Cohort                          n        Rama (%)                H/E/C (%)          Helix-rich (%)              HB         dSASA (Å2 )

PPI BB gen                  600                 99.9           71.2/7.2/21.6                    73.8            8.9                840.8
PPI BB ref                  600                 99.9           72.9/6.2/21.0                    79.5         14.6                  894.4

PPI AA gen                  600                 99.9           72.1/6.5/21.5                    78.5            7.1                870.2
PPI AA ref                  600                 99.8           70.9/6.8/22.3                    77.3         13.8                1030.3

SM-77 gen                   600                 99.9           81.8/2.7/15.4                    88.7            3.9              380.4∗
SM-77 ref                   600                 99.9           81.7/2.6/15.7                    89.0            4.2              433.0∗

M-CSA gen                   600                 99.9           77.4/3.9/18.7                    77.2            9.6                284.0
M-CSA ref                   600                 99.9           78.4/3.3/18.3                    80.3         11.7                  326.8

DNA ﬁxed, gen                 11                99.9           82.6/0.0/17.4                  100.0             8.4                570.4
DNA ﬁxed, ref                 11              100.0            82.2/0.0/17.8                  100.0          16.4                  710.9

DNA unﬁxed, gen               13                99.8           78.5/0.3/21.1                  100.0          11.6                  567.4
DNA unﬁxed, ref               13                99.8           78.5/0.0/21.5                  100.0          18.8                  626.2
We compared passing designs before (gen) and after AF3 refolding (ref), using stratiﬁed samples for the main benchmarks (n = 600)
and all available passing DNA structures (11 ﬁxed, 13 unﬁxed).
Clash-free percentages refer to contacts within the binder (< 2.0 Å, |i − j| ≥ 2, excluding disulﬁdes), between chains (< 2.0 Å) and with
the ligand (< 1.8 Å), respectively. C–N is the mean absolute peptide-bond length error (Å). The last two columns give the percentages
with no Cα breaks (< 3.0 or > 4.2 Å) and no cis bonds before residues other than proline (|ω | < 90◦ ).
Rama gives the fraction in favoured Ramachandran regions using coarse boundaries, excluding Gly and Pro (0.00–0.06% outliers). All
rows had 100.0% L-Cα chirality (( N − Cα ) × (C − Cα ) · (Cβ − Cα ) > 0, 0.0% inverted). H/E/C gives mean helix, sheet and coil
percentages. The helix-rich fraction (H > 50% and E < 5%) uses a separate criterion from Section 4.4.
HB is the mean number of interchain N/O contacts at 2.3–3.5 Å, without an angle cutoff. dSASA is median buried area,
0.5(SASA A + SASAB − SASA AB ) in Å2 (n = 60 PPI, 53/56 M-CSA, 11/13 DNA). ∗ For SM-77, element-speciﬁc van der Waals radii
(n = 100) gave mean/median areas of 410.1/380.4 Å2 before and 456.7/433.0 Å2 after refolding.




                                                                    63

## Page 64

HyDeNovo-1.0 Technical Report                                                                                                 Hyra Team


Table A49: RDKit checks of ligand heavy-atom geometry in passing SM-77, M-CSA and temporal holdout
designs.

Cohort                         n     Sanit.   0 <0.95 Å    0 >2.2 Å        Min d   Max b.    Ring OOP med (p95)     Int. RMSD med (p90)

SM-77∗ gen                  244    100.0%        100.0%       96.7%        1.230    1.619        0.0125 (0.0300)             0.904 (1.929)
SM-77∗ ref                  244    100.0%        100.0%       98.0%        1.240    1.550        0.0023 (0.0131)                         —
M-CSA (22 CCDs) gen         200    100.0%        100.0%      100.0%        1.230    1.590        0.0129 (0.0724)             0.980 (2.159)
M-CSA (22 CCDs) ref         200     99.5%         99.5%      100.0%        1.244    1.540        0.0018 (0.0141)                         —
OOD SM (18 CCDs) gen          40   100.0%        100.0%      100.0%        1.214    1.606        0.0136 (0.0316)                         —

RDKit measurements compare passing complexes before (gen) and after AF3 refolding (ref). Ring OOP is the smallest out-of-plane
RMSD across ﬁve- and six-membered rings per ligand, estimated by singular value decomposition (n = 207/209 SM-77, 127/139
M-CSA, 34 OOD SM). Int. RMSD measures the change in internal ligand heavy-atom geometry. Mean values were 0.971 Å for SM-77
and 1.149 Å for M-CSA, with 29.9% and 28.0% below 0.5 Å, respectively.
RDKit inferred single bonds from PDB coordinates, omitting formal bond orders and aromaticity. These checks alone cannot establish
stereochemical validity or internal strain. In a separate test, mmCIF chemical-component bond records yielded valid canonical SMILES
for 104/104 ligands with non-alphanumeric or ﬁve-character identiﬁers.
∗ SM-77 uses 2 generic residue names for 77 ligands in the benchmark CIFs. Nearest-neighbour distances above 2.2 Å (3.3%/2.0%)

reﬂect metal ions, clusters or long heavy-atom bonds.



Table A50: Topology of passing and failing monomers at L = 400, 500, 800 and exploratory results at
L = 1,000–1,500.

Cohort              n         H/E/C (%)        Share      R g ratio        RCO      LR/res      8-mer rep                          Heptad

Boltz-2 panel without MPT (L = 400, 500, 800). Share of helix-rich designs (H > 50% and E < 5%)
L = 400 pass        8      88.0/0.7/11.2       87.5%          0.89         0.216     1.143          0.226                            0.679
L = 500 pass        8      87.7/0.7/11.7      100.0%          0.87         0.221     1.486          0.082                            0.658
L = 800 pass        5      88.7/0.3/11.0      100.0%          0.87         0.198     1.310          0.162                            0.637
L = 800 fail        3      88.2/0.2/11.6      100.0%          0.91         0.157     0.800          0.364                            0.610

Exploratory long chains (L = 1,000–1,500, means). Share with E < 5% irrespective of helix content
L = 1,000          17      85.3/2.3/12.4       82.4%          0.90         0.112        —           0.190                            0.715
L = 1,200           4      87.4/1.2/11.4      100.0%          0.90         0.115        —           0.234                            0.721
L = 1,500           3      88.4/0.0/11.6      100.0%          0.92         0.096        —           0.226                            0.778

H/E/C gives the mean fractions of residues in helices, sheets and coils. Column four uses the composition criterion in each panel
heading, distinct from the fold classiﬁcation in Section 4.4. At each of the ﬁrst three lengths, we evaluated eight designs with Boltz-2 at
RMSD ≤ 2.0 Å and pLDDT ≥ 70. At L = 800, 5/8 passed and 3/8 failed. In a separate AF3 evaluation at RMSD ≤ 1.5 Å, 14/24 passed
without MPT and 13/24 with HyDeNovo-1.0 (Table A15).
The R g ratio is R g /(2.2 L0.38 ). RCO is relative contact order. LR/res counts long-range Cα contacts (≤ 8 Å, |i − j| ≥ 24) per residue.
The 8-mer repeat fraction is the share of residues in repeated 8-mers. Corresponding 12-mer fractions were 0.085 at L = 400, 0.005 at
L = 500 and 0.043 versus 0.178 for passes and failures at L = 800. Heptad measures the maximum hydrophobic fraction at two of
seven heptad positions in helices.
At L = 800, all eight designs were helix-rich (100%). Passing designs were more compact, had higher RCO and more long-range
contacts, and showed less sequence repetition, consistent with globular multi-helical folds. At L = 1,000, 14/17 had less than 5% sheet.
One design contained 15.4% sheet, 64.7% helix and 19.9% coil with an 8-mer repeat fraction of 0.0.




                                                                      64

## Page 65

HyDeNovo-1.0 Technical Report                                                                                        Hyra Team


Table A51: Similarity of 336 passing designs to PDB40 structures using Foldseek 3Di+AA and TM-align-fast.

                                    3Di+AA (-s 9.5, exact TM)                       TM-align-fast (–tmscore-threshold 0.3)

Cohort             n     Med       p90      Max      <0.5     <0.7       ID      Hit     Med       p90      Max              <0.5

PPI backbone      60    0.495    0.651     0.784     51.7      93.3    14.8    60/60    0.659    0.802    0.862                3.3
PPI all-atom      60    0.491    0.719     0.815     56.7      86.7    14.8    60/60    0.648    0.799    0.904                8.3

SM-77             60    0.443    0.563     0.784     75.0      96.7    16.5    60/60    0.621    0.737    0.879                3.3
M-CSA             60    0.334    0.485     0.552     91.7    100.0     15.2    60/60    0.520    0.640    0.742               41.7

DNA ﬁxed          11    0.454    0.511     0.540     72.7    100.0     20.2    11/11    0.530    0.664    0.739               18.2
DNA unﬁxed        13    0.420    0.506     0.538     84.6    100.0     14.8    13/13    0.562    0.637    0.667               30.8

Temporal PPI      30    0.425    0.565     0.680     66.7    100.0     13.4    24/30    0.611    0.702    0.728               33.3
Temporal SM       30    0.423    0.555     0.621     70.0    100.0     15.4    30/30    0.612    0.726    0.752                6.7
Long (1k–1.5k)    12    0.139    0.160     0.282    100.0    100.0     14.0     1/12    0.000    0.000    0.375              100.0

For 336 passing designs, qTM is the query-normalized TM-score of the closest PDB40 match. The index contains 298,252 chains from
40,540 of the 40,561 requested RCSB representatives (40% sequence identity). The < 0.5 and < 0.7 columns and median top-hit
identity (ID) are percentages. A full PDB100 or AFDB search could yield closer matches.
3Di+AA (left, –alignment-type 2 –exact-tmscore 1 -e 10 –max-seqs 1000) gave qTM ≥ 0.8 for 3.3% of PPI all-atom designs and
0.0% elsewhere. Restricting PDB40 to pre-2024 entries left estimates unchanged to four decimal places in all nine cohorts.
TM-align-fast (right, –alignment-type 1 –tmalign-fast 1 –tmscore-threshold 0.3) assigned 0.0 when no hit reached 0.3. Hits met
this threshold for 24/30 temporal PPIs and 1/12 long chains. The share with qTM ≥ 0.8 was 11.7% for PPI BB, 10.0% for PPI AA, 3.3%
for SM-77 and 0.0% elsewhere.


Table A52: Sequence naturalness estimated by sampled single-site pseudo-log-likelihood under
HyPLM-MoE-3B (1.005 trillion amino acids, context 8,190) and ESM-2 650M.

Cohort                              n              HyPLM-MoE-3B PLL (mean ± std)                  ESM-2 650M PLL (mean ± std)

SM-77 ligands                      60                                 −1.303 ± 0.343                              −1.360 ± 0.338
M-CSA enzymes                      60                                 −1.667 ± 0.273                              −1.696 ± 0.270
PPI backbone                       60                                 −1.713 ± 0.314                              −1.783 ± 0.265
PPI all-atom                       60                                 −1.727 ± 0.262                              −1.761 ± 0.238
DNA ﬁxed                           11                                 −1.842 ± 0.149                              −1.874 ± 0.129
DNA unﬁxed                         13                                 −1.998 ± 0.200                              −2.012 ± 0.204
Native PDB reference               60                                 −1.306 ± 0.646                              −1.452 ± 0.509
HyPLM-MoE-3B (1.005 trillion amino acids, context 8,190) and ESM-2 650M (Lin et al., 2023) estimated masked pseudo-log-likelihood
(PLL) at up to 64 evenly spaced positions per passing sequence, covering all positions for L ≤ 64. Higher PLL indicates greater
sequence plausibility under the model.
The native reference included the ﬁrst 60 eligible chains from the temporal PDB test set (60–250 residues, 20 standard amino acids
only). Both models scored SM-77 near the native mean, M-CSA and PPI lower and duplex-DNA binders lowest. PLL varied less within
generated cohorts than among native chains.




                                                                65

## Page 66

HyDeNovo-1.0 Technical Report                                                                                              Hyra Team



J Cross-predictor comparisons and temporal benchmarks

To distinguish agreement among predictors from their ability to discriminate between partners, we ex-
amined designs generated without MPT (Section 3.4). The comparisons cover a stratiﬁed ESMFold2.1
sample (194/200), Protenix-mini v0.5.0 with and without templates, AF2-IG and receptor self-RMSD.
The decoy tests used 23 protein pairs and 43 ligand pairs selected by molecular-weight rank. Table A57
compares both training conditions with reference methods across the full temporal panel.

Table A53: Agreement among predictors for designs generated without MPT that passed the AF3 screen.
Protenix v0.5.0 and Boltz-2 used single sequences without templates. Both contributed to preference scoring.

                               Protenix v0.5.0 (MSA-free, template-free)                       Boltz-2 (MSA-free, template-free)

Cohort                  n     ipTM         ≥0.5/0.8     bRMSD       taRMSD       Strict         n    ipTM         ≥0.5/0.8      bRMSD

PPI backbone        46/46    0.136         10.9/8.7        0.61        33.41      6.5%     46/46     0.492       45.7/30.4          0.60
PPI all-atom        46/46    0.172         15.2/4.3        0.66        34.88      2.2%     46/46     0.492       47.8/26.1          0.62
SM-77 ligands†      56/60    0.899        96.4/71.4        0.40         0.64     66.1%     45/45     0.917      100.0/91.1          0.43
DNA ﬁxed‡           11/11    0.914        90.9/72.7        0.70         3.70     18.2%     11/11     0.950    100.0/100.0           0.73
DNA unﬁxed‡         13/13    0.925       100.0/92.3        0.49         5.34     23.1%     13/13     0.965    100.0/100.0           0.60
Temporal PPI        60/60    0.166        26.7/13.3        0.89        24.55      8.3%     48/48     0.244         25.0/8.3         1.00
Temporal SM§        40/40    0.965     100.0/100.0         0.37         0.33     95.0%     40/40     0.961      100.0/97.5          0.39

We sampled designs that passed the community or strict temporal AF3 screens. Protenix v0.5.0 and Boltz-2 used three recycles
without MSAs or receptor templates, with 20 and 40 steps, respectively. Boltz-2 assessed up to 48 designs per cohort. Both predictors
contributed to preference training (Table A46), which limits their independence as evaluators.
We report median ipTM, binder self-consistency RMSD (bRMSD, Å) and target-aligned binder RMSD (taRMSD, Å). Columns ≥ 0.5/0.8
give percentages with ipTM ≥ 0.5 and ≥ 0.8. Protenix Strict requires ipTM ≥ 0.8 and taRMSD < 2.0 Å.
† Protenix omitted 4/60 single-atom metal ions (Cu/Ni/Mn). Boltz-2 scored all 45 designs remaining after three exclusions from 48. ‡ All

available passes (11/13 ﬁxed, 13/16 unﬁxed). § All 40 strict temporal ligand passes, including 18 unseen post-2024 ﬁve-character CCD
entries supplied as canonical SMILES from mmCIF bond records.
For PPIs, 70.0–95.7% had bRMSD < 2.0 Å, although complex ipTM was below AF3. With single-sequence Protenix v0.5.0 and
cyclically shifted targets, cognate ipTM exceeded decoy ipTM in 14/23 pairs (60.9%, one-sided Wilcoxon p = 0.233). AUROC was
0.552 for ipTM and 0.541 for − min ipAE. The ipTM AUPRC was 0.579. Cognate and decoy ipTM were 0.911 and 0.155 for Der f 21
and 0.929 and 0.143 for BHRF1.




                                                                  66

## Page 67

HyDeNovo-1.0 Technical Report                                                                                      Hyra Team


Table A54: Performance of six open-weight predictors released in 2026. The 299 cases comprise 276 AF3-passing
designs and 23 PPI decoys.

Cohort            Scored / total      Median ipTM           ipTM IQR      ipTM ≥0.8       bRMSD        taRMSD        ipAE/ipDE
ESMFold2.1 (absent from preference scoring, 1-seq, 4 loops)
PPI BB                    46/46              0.881       [0.477, 0.931]       60.9%          0.55          2.66              0.76
PPI AA                    46/46              0.862       [0.325, 0.923]       54.3%          0.55          3.90              1.35
OOD PPI                   60/60              0.925       [0.877, 0.942]       85.0%          0.58          1.82              0.51
SM-77                     55/60              0.843       [0.716, 0.921]       67.3%          0.38          0.47              0.91
OOD SM                    38/40              0.960       [0.920, 0.972]       92.1%          0.35          0.34              0.47
DNA ﬁxed                  11/11              0.641       [0.544, 0.729]       27.3%          0.68          8.41              2.85
DNA unﬁxed                13/13              0.816       [0.533, 0.932]       53.8%          0.57          2.56              1.60
PPI decoy                 23/23              0.159       [0.116, 0.217]        0.0%          0.55         45.23             12.70
SimpleFold2-3B (absent from preference scoring, 1-seq, pure-TF)
PPI BB                    46/46              0.487       [0.217, 0.694]        8.7%          0.58         23.75              6.24
PPI AA                    46/46              0.377       [0.206, 0.656]        8.7%          0.57         19.41              6.82
OOD PPI                   60/60              0.533       [0.293, 0.772]       18.3%          0.94         26.04              5.40
SM-77                     55/60              0.805       [0.676, 0.873]       50.9%          0.50          1.54              1.56
OOD SM                    40/40              0.893       [0.846, 0.910]       85.0%          0.42          0.53              0.73
DNA ﬁxed                  11/11              0.302       [0.234, 0.411]        0.0%          0.76         22.31              2.11
DNA unﬁxed                13/13              0.596       [0.361, 0.671]        0.0%          0.72         28.89              1.48
PPI decoy                 23/23              0.322       [0.180, 0.480]        0.0%          0.81         43.34              7.89
Mol-1-base (absent from preference scoring, 1-seq)
PPI BB                    46/46              0.241       [0.166, 0.611]       17.4%          0.63         33.82              8.53
PPI AA                    46/46              0.265       [0.169, 0.445]       13.0%          0.63         38.33              8.13
OOD PPI                   60/60              0.201       [0.152, 0.390]       11.7%          0.90         25.44              9.63
SM-77                     56/60              0.907       [0.798, 0.963]       73.2%          0.40          0.74              0.85
OOD SM                    37/40              0.980       [0.952, 0.987]      100.0%          0.44          0.38              0.36
DNA ﬁxed                  11/11              0.847       [0.807, 0.929]       72.7%          0.70         10.82              0.72
DNA unﬁxed                13/13              0.838       [0.726, 0.935]       69.2%          0.70          8.00              1.08
PPI decoy                 23/23              0.224       [0.134, 0.301]        0.0%          0.64         49.71              9.11
OpenDDE-v2 (absent from preference scoring, 1-seq)
PPI BB                    46/46              0.186       [0.124, 0.718]       19.6%          0.60         24.92              9.46
PPI AA                    46/46              0.149       [0.116, 0.475]       13.0%          0.64         32.42             10.19
OOD PPI                   60/60              0.153       [0.117, 0.173]        1.7%          1.02         30.37             10.50
SM-77                     56/60              0.886       [0.806, 0.935]       75.0%          0.44          0.58              0.85
OOD SM                    37/40              0.940       [0.917, 0.963]       97.3%          0.37          0.34              0.61
DNA ﬁxed                  11/11              0.956       [0.940, 0.961]      100.0%          0.68          4.37              0.29
DNA unﬁxed                13/13              0.920       [0.904, 0.942]      100.0%          0.62         18.21              0.49
PPI decoy                 23/23              0.140       [0.116, 0.215]        0.0%          0.66         42.98             10.95
Promera (2606) (absent from preference scoring, 1-seq, prot/DNA only)
PPI BB                    46/46              0.182       [0.150, 0.504]       15.2%          0.58         34.52                —
PPI AA                    46/46              0.172       [0.139, 0.461]       13.0%          0.67         32.00                —
OOD PPI                   60/60              0.218       [0.159, 0.591]       15.0%          0.91         19.76                —
DNA ﬁxed                  11/11              0.937       [0.907, 0.949]      100.0%          0.72          4.75                —
DNA unﬁxed                13/13              0.888       [0.875, 0.911]       84.6%          0.70         12.04                —
PPI decoy                 23/23              0.155       [0.132, 0.212]        0.0%          0.61         48.66                —
Protenix-v1.0.0 (other version used for preference scoring, 1-seq)
PPI BB                    46/46              0.225       [0.179, 0.309]        4.3%          0.65         36.78             11.86
PPI AA                    46/46              0.257       [0.193, 0.340]        6.5%          0.60         40.98             10.73
OOD PPI                   60/60              0.237       [0.174, 0.411]       11.7%          0.93         31.33             10.97
SM-77                     56/60              0.955       [0.919, 0.965]       96.4%          0.41          0.66              0.49
OOD SM                    37/40              0.973       [0.966, 0.980]      100.0%          0.40          0.35              0.40
DNA ﬁxed                  11/11              0.905       [0.890, 0.933]       90.9%          0.74          4.20              0.75
DNA unﬁxed                13/13              0.865       [0.860, 0.909]       92.3%          0.63          7.07              0.92
PPI decoy                 23/23              0.201       [0.170, 0.276]        0.0%          0.66         42.58             12.50

RMSDs and interface errors are medians in Å. The last column reports minimum ipAE except for SimpleFold2-3B (complex ipDE) and
Promera (unavailable). Promera (2606) supported proteins and DNA only, with 0/60 SM-77 and 0/40 OOD SM entries in its ligand
dictionary.
SimpleFold2-3B used the ofﬁcial non-EMA trunk at 210,000 updates and its conﬁdence head, ESM C 6B (revision 94605596, 1:1
remapping from 1,048 to 808 keys) and E1-600M.
Four SM-77 entries were metal ions (two Cu, one Ni and one Mn). RDKit ETKDG failed for three A1EMZ cases (PDB 9m2l) in
Protenix-v1, Mol-1 and OpenDDE (37/40 OOD SM predictions each). ESMFold2.1 scored 38/40 cases (2 missing) and
SimpleFold2-3B scored 40/40.




                                                                67

## Page 68

HyDeNovo-1.0 Technical Report                                                                                                  Hyra Team


Table A55: ESMFold2.1 on a stratiﬁed sample, paired Protenix-mini v0.5.0 template tests and AF2-IG for
protein interfaces.

Cohort / setting                nok /n    ipTM med     Rate / win         bRMSD              taRMSD       Tgt / ipAE         ∆med (p) / note
ESMFold2.1 stratiﬁed community panel (194/200 scored; absent from preference scoring, 1-seq)
PPI BB (23 tgts)                60/60         0.880        65.0%            0.495              2.906                 —                    —
PPI AA (23 tgts)                60/60         0.888        63.3%            0.524              2.542                 —                    —
SM-77 (77 tgts)                 74/80         0.861        77.0%            0.403              0.458                 —                    —
Protenix-mini v0.5.0 paired template-variant comparison (MSA-free, 4 recycles, 5 steps)
PPI BB (+tmpl / no-tmpl)        46/46    0.868/0.142   91.3% win         0.57/0.66       2.07/33.75      0.298/15.00     +0.635 (6.18×10−10 )
PPI AA (+tmpl / no-tmpl)        46/46    0.824/0.158   82.6% win         0.61/0.74       2.31/36.84      0.320/13.72      +0.594 (2.58×10−9 )
OOD PPI (+tmpl / no-tmpl)       60/60    0.934/0.161   96.7% win         0.59/1.36       1.39/33.96      0.351/14.49     +0.706 (2.21×10−11 )
PPI decoy (+tmpl / no-tmpl)     23/23    0.177/0.143   47.8% win         0.60/0.60      43.47/38.80      0.322/13.80          −0.014 (0.820)
AF2-Multimer with initial guess (AF2-IG, 160/175 scored, used for preference alignment)∗
PPI BB                          40/46         0.821     65.0% std            0.48               1.90       5.72 ipAE             60.0% ≥0.8
PPI AA                          40/46         0.811     62.5% std            0.50               1.97       6.05 ipAE             55.0% ≥0.8
OOD PPI                         60/60         0.880     86.7% std            0.54               1.43       4.90 ipAE             81.7% ≥0.8
PPI decoy                       20/23         0.121      0.0% std            0.63              46.14      24.22 ipAE              0.0% ≥0.8

ESMFold2.1 assessed a stratiﬁed sample (60 designs per protein input, 80 ligand designs). Rate is the percentage with ipTM ≥ 0.8.
Tgt is median receptor self-RMSD (all RMSDs in Å). Default and template Protenix-mini v0.5.0 differ in weights and receptor input. We
used a two-sided paired Wilcoxon test for ipTM (p = 0.820 for decoys).
∗ Two-chain AF2-IG (three recycles, no MSA) scored all 160 single-chain cases at standard thresholds (ipAE < 10 Å, pLDDT ≥ 80).

Multichain targets H1, VEGFA and IL17A accounted for all 15 exclusions (six backbone, six all-atom, three decoy).



Table A56: Partner discrimination and agreement between predicted receptor structures.

Predictor or score                           Preference scoring           Pairs          AUROC             AUPRC           Win% (1-sided p)
Cognate and cyclically shifted PPI pairs (ipTM unless speciﬁed, 23 pairs or 17 single-chain pairs)
ESMFold2.1 (1-seq; neg-ipAE 0.904)                     Not used              23              0.902           0.930        91.3% (6.56×10−6 )
Protenix-mini-tmpl v0.5.0 (+tmpl)                   Same family              23              0.873           0.911        87.0% (1.31×10−5 )
AF2-IG (+IG, single-chain pairs)                           Used              17              0.706           0.795           82.4% (0.0013)
Promera (2606) iCS score (1-seq)                       Not used              23              0.701           0.714                — (0.019)
Boltz-2 conf. (1-seq; EF10 2.00)                           Used              23              0.667           0.756            60.9% (0.022)
Mol-1-base (1-seq)                                     Not used              23              0.626           0.703            60.9% (0.067)
Promera (2606) ipTM (1-seq)                            Not used              23              0.602           0.676            65.2% (0.071)
SimpleFold2-3B (1-seq)                                 Not used              23              0.582           0.641            56.5% (0.117)
OpenDDE-v2 (1-seq)                                     Not used              23              0.573           0.660            56.5% (0.059)
Protenix v0.5.0 base (1-seq)                               Used              23              0.552           0.579            60.9% (0.233)
Protenix v0.5.0 base (AF2-IG 17 pairs)                     Used              17              0.495           0.577            52.9% (0.482)
Protenix-v1.0.0 (1-seq)                            Other version             23              0.533           0.530            56.5% (0.435)
Protenix-mini-default v0.5.0 (1-seq)                Same family              23              0.439           0.467            30.4% (0.930)
Boltz-2 scores on 43 of 56 SM-77 pairs (|∆MW| median 23.5 Da, range 3.0–913.6 Da)
Ligand ipTM (cog 0.925 vs. dec 0.773)                     Used               43              0.812           0.819        79.1% (6.18×10−6 )
Binary binder prob. (0.567 vs. 0.381)                  Not used              43              0.668           0.693           65.1% (0.0048)
− log10 IC50 (potency head)                            Not used              43              0.535           0.591            46.5% (0.431)


Receptor self-RMSD (Å, med)              PPI BB           PPI AA               OOD PPI                 PPI decoy                     Regime
Protenix-mini-tmpl (+tmpl)                 0.30              0.32                     0.35                  0.32             Template-guided
ESMFold2.1 (1-seq, unique)                 1.87                —                      1.64                    —            PLM folds receptor
SimpleFold2-3B (1-seq)                     2.59              1.72                     2.52                  2.22           PLM folds receptor
OpenDDE-v2 (1-seq)                         6.64              9.12                    14.73                 10.13             MSA-dependent
Promera (2606) (1-seq)                    11.30             11.68                    11.54                 11.48             MSA-dependent
Mol-1-base (1-seq)                        11.53             12.88                    13.69                 11.58             MSA-dependent
Protenix-mini-default (1-seq)             15.00             13.72                    14.49                 13.80             MSA-dependent
Protenix-v1.0.0 (1-seq)                   15.56             15.49                    14.04                 15.58             MSA-dependent

Wilcoxon tests were paired and one-sided. Ligands were paired by molecular-weight rank (three differences > 100 Da). Of the Boltz-2
scores, only structural conﬁdence informed preference alignment. Median binary probability (fraction ≥ 0.5), estimated pIC50 and
median ipTM (fraction ≥ 0.8) were 0.573 (60.4%), 6.13 and 0.923 (87.5%) for SM-77 (48/56), 0.647 (60.5%), 5.84 and 0.958 (100.0%)
for temporal ligands (38/40) and 0.356 (33.3%), 5.95 and 0.774 (39.2%) for decoys (51/56). Potency showed little discrimination in
complete pairs (AUROC 0.535, p = 0.431).




                                                                    68

## Page 69

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table A57: Temporal results by chain continuity, single-sequence protein prediction and ligand scoring
criterion.

PPI method (N = 180)               AF3 c14       AF3 cb16        PTX-m c14         PTX-m cb16       ESM2.1 c14        ESM2.1 cb16

PPI targets with continuous (c14) or discontinuous (cb16) numbering after cropping

HyDeNovo-1.0                          51/84           31/96            50/84             52/96             52/84               46/96
No MPT                                50/84           28/96            44/84             35/96             53/84               62/96
RFD4-Proteina Medium                  18/84           17/96            11/84             16/96             26/84               18/96
BoltzGen-1 + SolMPNN                  17/84            2/96            19/84              3/96             29/84                6/96
PXDesign (0.1.0) + SolMPNN             9/84            3/96             8/84             10/96             11/84               18/96
Promera (2606) + SolMPNN               0/84            0/96             0/84              0/96              0/84                0/96
OpenDDE-v2 + SolMPNN                   0/84            0/96             0/84              0/96              0/84                0/96


PPI, single sequence (N = 180)                ipTM med        bRMSD (Å)            ipTM≥0.8       Tgt     ipTM≥0.8, ta≤2            Tgt

Mol-1-base (HyDeNovo-1.0)                         0.214              0.88      23/180 (12.8%)    9/30         4/180 (2.2%)      1/30
Mol-1-base (No MPT)                               0.183              0.95       13/180 (7.2%)    7/30         3/180 (1.7%)      1/30
Mol-1-base (RFD4-Proteina Medium)                 0.158              1.26        3/180 (1.7%)    2/30         1/180 (0.6%)      1/30
Protenix-v1.0.0 (HyDeNovo-1.0)                    0.221              0.95       14/180 (7.8%)    5/30         6/180 (3.3%)      2/30
Protenix-v1.0.0 (No MPT)                          0.230              0.93        9/180 (5.0%)    4/30         4/180 (2.2%)      2/30
Protenix-v1.0.0 (RFD4-Proteina Medium)            0.175              1.46        2/180 (1.1%)    2/30         1/180 (0.6%)      1/30


Ligand predictor and method (N = 180)          ipTM med        ipTM≥0.8, ta≤2 (tgt)       ipTM≥0.8, b≤2 (tgt)        ipTM≥0.8 (tgt)

ESMFold2.1 (HyDeNovo-1.0)                           0.808                   50.6% (28)              51.7% (28)           51.7% (28)
ESMFold2.1 (No MPT)                                 0.872                   63.9% (29)              65.0% (29)           65.6% (29)
ESMFold2.1 (RFD4-Proteina Medium)                   0.779                   46.1% (27)              46.1% (27)           47.8% (27)
ESMFold2.1 (BoltzGen-1)                             0.681                    15.0% (9)              18.3% (13)           21.7% (15)
Mol-1-base (HyDeNovo-1.0)                           0.939                   69.4% (29)              75.0% (30)           75.0% (30)
Mol-1-base (No MPT)                                 0.938                   67.2% (29)              73.9% (30)           73.9% (30)
Mol-1-base (RFD4-Proteina Medium)                   0.842                   44.4% (28)              52.8% (30)           57.2% (30)
Mol-1-base (BoltzGen-1)                             0.618                    10.6% (8)              17.8% (12)           21.7% (15)
Protenix-v1.0.0 (HyDeNovo-1.0)                      0.956                   82.8% (30)              94.4% (30)           95.6% (30)
Protenix-v1.0.0 (No MPT)                            0.956                   78.3% (30)              92.2% (30)           92.2% (30)
Protenix-v1.0.0 (RFD4-Proteina Medium)              0.928                   62.2% (29)              75.0% (30)           77.8% (30)
Protenix-v1.0.0 (BoltzGen-1)                        0.696                   22.2% (13)              39.4% (18)           43.9% (20)

Protein interfaces. Before renumbering for BoltzGen-1, 14 targets had consecutive sequence IDs (c14, 84 attempts) and 16 had gaps
(cb16, 96 attempts). AF3 uses the backbone criterion. Protenix-mini-tmpl (PTX-m) uses ipTM ≥ 0.8 and taRMSD ≤ 2 Å. ESMFold2.1
uses ipTM ≥ 0.8 alone in this panel. The middle panel excludes MSAs and templates.
Predictor coverage. All pass rates use 180 attempts. Tgt denotes targets with at least one pass. RMSDs are in Å. The Mol-1-base
median uses the 176 available ligand scores for HyDeNovo-1.0. The four numerical failures count against the pass rate. The
BoltzGen-1 ligand evaluation used custom CCD topologies without templates and symmetry-aware RMSD based on RDKit graph
isomorphism.
Calibration. We compared standalone AF3-JAX with the No MPT evaluation on four protein and four ligand designs. A protein
example gave the same pTM (89.0), ipTM (90.0) and minimum ipAE (0.840 Å) with backbone taRMSDs of 1.224 and 1.264 Å. A ligand
example gave ipTM of 89.0 in both runs, minimum ipAE of 1.915 and 1.965 Å and bRMSD of 0.501 and 0.475 Å.
Reference methods and No MPT. The 1,268 AF3-JAX evaluations comprised 1,260 baseline predictions and eight calibration
predictions. Of 5,040 other evaluations, 3,420 used ESMFold2.1, Mol-1 or Protenix-v1.0.0, 1,080 used Protenix-mini-tmpl v0.5.0 on
protein interfaces and 540 used Boltz-2 on ligands.




                                                                69

## Page 70

HyDeNovo-1.0 Technical Report                                                                                                 Hyra Team



K Stereochemistry, speciﬁcity, dynamics and ligand controls

The analyses below examine local stereochemistry, DNA sequence speciﬁcity and conformational
ensembles in designs generated without MPT. Tables 5 and A72 report the analyses available for
HyDeNovo-1.0. The ﬁnal two tables cover the OpenBind-BC1 panel and tokenizer reconstruction.

Table A58: Ligand geometry and within-target chiral consistency for designs generated without MPT. We
compared designs with AF3 refolds using PoseBusters v2 (0.6.5).

PoseBusters v2 (0.6.5) check              SM gen          SM ref          M-CSA gen           M-CSA ref          OOD gen        OOD ref

All checks pass                           79.51%          79.10%               74.00%           55.50%             92.50%        90.00%
Bond lengths                             100.00%        100.00%                100.00%          99.50%            100.00%       100.00%
Bond angles                              100.00%        100.00%                100.00%          99.50%            100.00%       100.00%
Internal steric clash                     99.18%          99.18%               100.00%          99.50%            100.00%       100.00%
Aromatic ring ﬂatness                    100.00%        100.00%                100.00%         100.00%            100.00%       100.00%
Double-bond ﬂatness                      100.00%        100.00%                100.00%         100.00%            100.00%       100.00%
Non-aromatic ring non-ﬂatness             98.36%          97.95%               87.00%           73.50%            100.00%       100.00%
Internal energy                          100.00%        100.00%                100.00%          99.50%            100.00%       100.00%
InChI convertible                         90.57%          90.57%               100.00%         100.00%            100.00%       100.00%
Min. distance to protein                  82.38%          82.38%               85.50%           76.00%             92.50%        90.00%
Volume overlap with protein               97.13%          97.13%               99.50%           98.00%            100.00%       100.00%

Stereochemical consistency (generated vs. AF3-refolded isomeric SMILES)
Isomeric match (all)                      77.87%                —              65.00%                —             65.00%              —
Isomeric match (chiral)               44.68% (94)               —        49.28% (138)                —         36.36% (22)             —
Within-target majority isomer             87.50%          60.23%               100.00%          72.39%             83.33%        66.67%
Targets 100% consistent                     17/25            4/25                20/20             6/20                5/6            2/6

PoseBusters v2 (0.6.5, dock) used formal bond orders and aromaticity from mmCIF chemical-component records. Coverage was
244/250 for SM-77, 200/200 for M-CSA and 40/40 for OOD SM. All cohorts passed the loading, sanitization, connectivity, radical,
maximum-distance, cofactor and water checks (100.0%).
Non-polymer ligands bypass Bio-VA-VAE during decoding. For M-CSA, 134 designs across 20 targets qualiﬁed for the within-target
analysis. Agreement with the majority stereoisomer was 100.0% before and 72.39% after refolding.



Table A59: Backbone stereochemistry and clashes at 0.75 times the van der Waals distance in eight passing
cohorts before and after refolding.

Cohort (gen / ref)         n     Rama fav%              Out%        Cis-nP%       C–N err%           Cβ (Å)        Intra/1k    Inter/cplx

PPI BB                  300      99.88/99.85      0.010/0.016        0.0/0.0      3.46/0.00      0.036/0.040     0.95/0.21      0.36/0.31
PPI AA                  300      99.93/99.85      0.010/0.017        0.0/0.0      3.69/0.00      0.039/0.039     1.02/0.21      0.34/0.37
SM-77                   300      99.94/99.91      0.003/0.005        0.0/0.0      0.83/0.00      0.051/0.031     2.02/0.27      0.22/0.37
M-CSA                   300      99.87/99.87      0.019/0.015        0.0/0.0      1.25/0.00      0.049/0.036     1.02/0.36      0.67/1.55
DNA ﬁx                     11   99.93/100.00      0.000/0.000        0.0/0.0      2.94/0.00      0.034/0.029     1.87/1.36      1.09/4.82
DNA unﬁx                   13    99.82/99.82      0.000/0.059        0.0/0.0      1.11/0.00      0.036/0.031     1.82/0.29      0.54/2.15
OOD PPI                    76    99.92/99.85      0.024/0.060        0.0/0.0      2.96/0.00      0.039/0.044     0.93/0.26      0.42/0.43
OOD SM                     40    99.79/99.82      0.020/0.020        0.0/0.0      0.91/0.00      0.050/0.030     2.20/0.21      0.05/0.10

Paired entries give values before and after AF3 refolding. D-amino acids accounted for 0.0% in all eight cohorts. Intra/1k and Inter/cplx
count heavy-atom pairs with d < 0.75(ri + r j ), excluding disulﬁde SG–SG pairs and |i − j| < 2. Before refolding or relaxation, C–N
bond-length deviations were more frequent (0.83–3.69% versus 0.0%), as were intrachain overlaps (0.93–2.20 versus 0.21–1.36 per
1k atoms).




                                                                    70

## Page 71

HyDeNovo-1.0 Technical Report                                                                                             Hyra Team


Table A60: Duplex DNA sequence speciﬁcity in 24 designs and 3 wild-type controls (162 refolds).

Subset / metric               Cognate          GC-shuf.   Inv. R/Y        AUC shuf        Win% (p) shuf    AUC inv        Win% (p) inv

Protenix v0.5.0 (used in preference scoring)
All (n=24) ipTM                   0.853           0.876     0.855            0.467        45.8% (0.835)         0.502    50.0% (0.781)
All (n=24) taRMSD (Å)              6.04           25.80     14.60            0.807    87.5% (2.66×10−5 )        0.660    66.7% (0.068)
Fixed (n=11) ipTM                 0.838           0.836     0.860            0.504        63.6% (0.618)         0.496    54.5% (0.740)
Fixed (n=11) taRMSD (Å)            3.76           20.42     10.05            0.893       90.9% (0.0068)         0.636    72.7% (0.160)
Unﬁxed (n=13) ipTM                0.865           0.887     0.850            0.367        30.8% (0.927)         0.503    46.2% (0.632)
Unﬁxed (n=13) taRMSD (Å)          13.92           27.57     16.07            0.775       84.6% (0.0023)         0.627    61.5% (0.108)
Boltz-2 (used in preference scoring)
All (n=24) ipTM                   0.966           0.940     0.953            0.764       79.2% (0.0020)         0.652    66.7% (0.057)
All (n=24) taRMSD (Å)              4.00           25.57     15.34            0.877    79.2% (1.51×10−5 )        0.719   75.0% (0.0029)
Fixed (n=11) ipTM                 0.954           0.907     0.951            0.777        90.9% (0.021)         0.628    63.6% (0.232)
Fixed (n=11) taRMSD (Å)            4.58           22.32     16.05            0.835       72.7% (0.0093)         0.835   81.8% (0.0068)
Unﬁxed (n=13) ipTM                0.968           0.947     0.956            0.757        69.2% (0.034)         0.651    69.2% (0.064)
Unﬁxed (n=13) taRMSD (Å)           3.65           27.03     15.07            0.893    84.6% (6.10×10−4 )        0.651    69.2% (0.084)
Wild-type positive controls (max protein–DNA ipTM, single-sequence)
WT 7M5W (PTX)                     0.271           0.232     0.229          WT (B2):               0.985         0.981           0.980
WT 7N5U (PTX)                     0.126           0.180     0.113          WT (B2):               0.976         0.932           0.975
WT 7RTE (PTX)                     0.144           0.101     0.102          WT (B2):               0.937         0.860           0.945

Two predictors evaluated 24 available passing designs and three wild-type (WT) controls under three duplex conditions, giving 162
refolds without MSAs. Both predictors contributed to preference alignment. GC-shuf. permutes paired strand A to maximize Hamming
distance from A and its reverse complement while preserving GC content and overhangs. Inv. R/Y exchanges A↔T and C↔G.
For both predictors, taRMSD distinguished cognate from altered duplexes more clearly than ipTM. Discrimination by ipTM was weak for
Protenix v0.5.0 and modest for Boltz-2. The last three WT columns give Boltz-2 ipTM for cognate, GC-shufﬂed and inverted duplexes.
Boltz-2 conﬁdence remained high on altered WT duplexes. Protenix conﬁdence was low for all three WT proteins.
Unadjusted one-sided paired Wilcoxon signed-rank tests assess higher cognate ipTM or lower cognate taRMSD. The 24 designs
spanned only 3 targets, limiting generalization.



Table A61: BioEmu2 ensembles for all 13 proteins with 24 conformers each.

Protein / group                           L       Med RMSD (Å)              <2 Å       <3 Å      Pairwise (Å)           Mean RMSF (Å)

Group summaries (24 equilibrium conformers per protein, predictor absent from preference scoring)
Monomers (L=400, n=5)                     —                1.045          87.5%       88.3%            1.001                       —
PPI binders alone (n=5)                   —                1.429          60.8%       73.3%            1.420                       —
Cropped PPI targets alone (n=3)           —               12.495            0.0%       0.0%           10.373                       —
Individual proteins (13/13 succeeded)
Monomer L400-0                         400                 0.708          100.0%      100.0%           0.807                    0.528
Monomer L400-1                         400                 0.918          100.0%      100.0%           0.965                    0.651
Monomer L400-2                         400                 1.045          100.0%      100.0%           1.001                    0.617
Monomer L400-3                         400                 1.108          100.0%      100.0%           1.126                    0.723
Monomer L400-4                         400                 4.186          37.5%       41.7%            4.230                    2.424
Binder PD-1                               95               1.405          100.0%      100.0%           1.420                    0.933
Binder Claudin-1                       150                 1.429          100.0%      100.0%           1.276                    0.717
Binder BBF14                              88               1.132          95.8%       100.0%           1.290                    0.915
Binder CD45                            148                 2.849            8.3%      66.7%            2.399                    1.568
Binder IFNAR2                             92               5.901            0.0%       0.0%            4.556                    3.153
Target PD-1 (crop)                     115                17.097            0.0%       0.0%            8.966                   11.093
Target IFNAR2 (crop)                   103                12.236            0.0%       0.0%           10.373                    7.964
Target CD45 (crop)                        88              12.495            0.0%       0.0%           11.904                    9.087

BioEmu2 preview (microsoft/bioemu2, MIT licence) played no role in training. Equilibrium mode yielded 24 conformers per protein.
RMSD uses the design as reference. Pairwise gives the median RMSD across 276 conformer pairs.
Native PPI target fragments deviated after cropping and removing partners and MSAs (median 12.50 Å). Overall, 4/5 monomers at
L = 400 and 3/5 PPI binders evaluated alone remained close to the designed backbone.




                                                                     71

## Page 72

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table A62: OpenBind-BC1 results for 10 targets and 160 Boltz-2 predictions, with a separate check for unknown
residues.

OpenBind-BC1 target              MW (Da)         Heavy          Pass (≥0.8, ≤2 Å)        ipTM med         ipTM max            bRMSD (Å)

BC-001                               278.3           21                      15/16           0.923               0.982             0.513
BC-360                               189.2           13                      13/16           0.922               0.964             0.433
BC-037                               226.1           12                      11/16           0.879               0.963             0.587
BC-337                               191.2           14                      15/16           0.916               0.987             0.329
BC-025                               205.3           15                      14/16           0.972               0.987             0.390
BC-016                               302.3           23                      14/16           0.935               0.983             0.420
BC-355                               232.3           17                      12/16           0.907               0.964             0.468
BC-227                               463.9           33                      14/16           0.864               0.978             0.479
BC-098                               281.2           16                      13/16           0.945               0.984             0.493
BC-021                               334.2           20                      11/16           0.884               0.973             0.450
Aggregate (10/10 solved)                —            —           132/160 (82.5%)             0.919       89.4% ≥0.8                0.427


Residue-level vocabulary check         CIFs      Protein res.       UNK           UNK%                                            Notes

Passing structures, seven cohorts       276           56,033            0     0.00000%                                      0 non-std Cα
OpenBind-BC1 generated CIFs             160           19,317            0     0.00000%                                      0 non-std Cα
Temporal generated CIFs                 360           72,920            1     0.00137%       1 UNK on 9u8o A1L8V (caught pre-oracle)
Total checked                           796          148,270            1     0.00067%                         Caught by pre-oracle ﬁlter

The OpenBind-BC1 panel includes 10 of 400 challenge targets and 16 designs per target. Boltz-2 scored all 160 designs in
single-sequence mode. The Boltz-2 family also contributed to preference scoring. Table 2 reports the separate AF3 benchmark. The
lower panel summarizes unknown residues across 796 structure ﬁles from overlapping cohorts. Public RFdiffusion3 results use the
RFD4-Proteina catalogue at 200 attempts per target. Table A7 describes the local comparison.



Table A63: Preservation of non-polymer coordinates with standard and calibrated decoders across 108
complexes.

Tokenizer (τ = 0)             SM bypass (Å)      Raw dec. (Å)           Prot all (Å)   PDB (40)   SM-77 (30)    M-CSA (20)     OOD (18)

Reference QAT (10k, BF16)            0.000000             9.35     0.1648 (0.1570)       0.2146      0.1211          0.1135       0.1265
Calibrated (BF16)                    0.000000             9.35     0.0769 (0.1235)       0.2094      0.0651          0.0649       0.0635
Calibrated (INT8-W8A8)               0.000000             9.35     0.0812 (0.1276)       0.2112      0.0693          0.0693       0.0675

Five complexes failed preparation, leaving 108 for analysis. All 25,367 protein tokens carried local latent vectors. Each of the 5,151
non-polymer tokens represented one atom and bypassed the encoder. For ligand RMSD and mean absolute bond-length error (5,149
bonds), the mean, median and maximum were all 0.000000 Å. The unused ﬁrst decoder output had a median error of 9.35 Å (mean
11.91 Å).
Prot all gives the median (mean) protein all-atom RMSD. Calibration reduced the median from 0.1648 to 0.0769 Å in BF16 and to
0.0812 Å in W8A8 (difference 0.0043 Å). The larger BF16 changes occurred in generated complexes (approximately 0.114–0.127 to
0.064–0.065 Å). The median for post-2024 PDB structures fell from 0.2146 to 0.2094 Å. Relative to the reference after 10,000 QAT
updates, all 347 encoder tensors remained identical (maximum change 0.000000) and 352 decoder tensors changed (maximum
0.099063). The comparison isolates changes after QAT.




                                                                   72

## Page 73

HyDeNovo-1.0 Technical Report                                                                                            Hyra Team



L    Functional annotation and the effect of partner removal

To separate the information in a protein from the location of its partner, we compared predictions with
and without the partner. The annotation panel comprised 187 structures deposited after 2024. For
site prediction, 29 evaluations on panels of 240 and 256 complexes included reference methods and
SiteHead evaluated directly and from stored features. Paired bootstrap intervals quantify uncertainty
in the differences.
Table A64: Sensitivity of functional annotation to reference method in 187 PDB complexes below 30%
sequence identity.

Method / setting                            GO MF (117)      GO BP (77)      GO CC (82)       EC (56)    InterPro (85)     ALL (187)

Training-frequency prior                          0.3192           0.2571          0.4715      0.3339           0.0743         0.2047

FuncHead (zero-shot, 187 annotated post-2024 PDBs)

FuncHead (τ = 0, partner removed)                 0.5098           0.3971          0.5186      0.5213           0.6943         0.4075
FuncHead (τ = 0, intact complex)                  0.5287           0.3697          0.5042      0.5663           0.6463         0.3896
FuncHead (τ = 1, partner removed)                 0.5012           0.4006          0.5014      0.5392           0.6753         0.3957
FuncHead (τ = 1, intact complex)                  0.5130           0.3711          0.5125      0.5677           0.6691         0.3811

HyPLM-MoE-3B (15k pre-2024 DB; backbone struct. pool through 2026-09-16)∗

Cosine NN (all, top-1)                            0.2953           0.2382          0.3755      0.2115           0.1159         0.2018
Cosine NN (all, k = 25)                           0.3746           0.2955          0.5002      0.2898           0.1097         0.2378
Cosine NN (≤30% ID, k = 25)                       0.3592           0.2944          0.5046      0.2703           0.0979         0.2417
Cosine NN (all, k = 50)                           0.3907           0.2895          0.5237      0.3346           0.0911         0.2554
In-panel 5-fold CV ridge                          0.3096           0.2607          0.4788      0.3379           0.0000         0.2032

ESM-2 650M (15k pre-2024 DB)

Cosine NN (all, top-1)                            0.4167           0.3126          0.4993      0.3867           0.4110         0.3472
Cosine NN (≤30% ID, top-1)                        0.4079           0.2973          0.4930      0.3856           0.4277         0.3250
Cosine NN (all, k = 25)                           0.4262           0.3191          0.5190      0.3828           0.2720         0.2884
Cosine NN (≤30% ID, k = 25)                       0.4183           0.3119          0.5232      0.3752           0.2810         0.2918
Cosine NN (all, k = 50)                           0.4266           0.3377          0.5167      0.3802           0.2625         0.2794
In-panel 5-fold CV ridge                          0.3090           0.2635          0.4881      0.3478           0.0110         0.2031

Foldseek PDB100 NN (182/187 with hit; identical at all / ≤50% / ≤30% ID)

Foldseek (top-1)                                  0.5913           0.5179          0.5435      0.6103           0.8328         0.5185
Foldseek (k = 20, TM-weighted)                    0.5885           0.5197          0.5475      0.6390           0.8593         0.5496
Foldseek (k = 50, bitscore-weighted)              0.6078           0.5224          0.5271      0.6365           0.8435         0.5455

We evaluated 5,120 terms on 187 annotated post-2024 PDB entries (< 30% sequence identity). The reference set comprised 15,000
of 204,175 eligible pre-2024 training structures, excluding the 256-entry panel and all 9xxx identiﬁers.
∗ HyPLM-MoE-3B (1.005 trillion amino acids, context 8,190) searched the same 15,000 entries. Its auxiliary training data included

structures through 16 September 2026, which may have improved its scores.




                                                                 73

## Page 74

HyDeNovo-1.0 Technical Report                                                                                      Hyra Team


Table A65: Effect of partner removal on site prediction across 29 evaluations in the standard panel (n = 240).

                             Training    Intact                    Partner removed                         Decoy present

Conﬁguration             s     Params    Macro    Macro      PPI      Lig   Lig-NT      NA     Med        DT    DM-all    DM-ni

Baseline (direct)        1          —    0.9998   0.5803   0.456    0.577    0.599   0.708    0.582   0.5625    0.8912   0.8945
Baseline (stored)        1        3.8k   0.9998   0.5804   0.456    0.577    0.599   0.708    0.582   0.5624    0.8911   0.8944

Distance (intact)        0          —    1.0000       —       —        —        —        —       —         —    0.3787   0.4138
RSA (partner removed)    0          —    0.5839   0.5839   0.681    0.499    0.503   0.572    0.579   0.5839    0.5908   0.6000
Zero-shot −Cβ10          0          —    0.5869   0.5869   0.710    0.459    0.448   0.591    0.585   0.5869    0.6288   0.6392
Zero-shot +Cβ12          0          —    0.4167   0.4167   0.285    0.551    0.572   0.415    0.417   0.4167    0.3721   0.3616
Zero-shot −HSE-up12      0          —    0.5873   0.5873   0.687    0.477    0.491   0.598    0.586   0.5873    0.5977   0.6077

Geom logreg              3          27   0.6444   0.6444   0.720    0.595    0.648   0.619    0.641   0.6444    0.5135   0.5279
Geom+AA logreg           3          90   0.6603   0.6603   0.729    0.610    0.662   0.642    0.665   0.6603    0.4986   0.5147
Geom+AA MLP              3        4.2k   0.6776   0.6776   0.740    0.632    0.689   0.661    0.684   0.6776    0.5039   0.5218

Lin (0%)                 3        3.8k   0.9999   0.6071   0.472    0.614    0.655   0.736    0.603   0.5916    0.8299   0.8350
Lin FT (50%)             3        3.8k   0.9996   0.7302   0.676    0.682    0.732   0.833    0.730   0.6892    0.7775   0.7871
Lin (50%)                3        3.8k   0.9990   0.7563   0.721    0.699    0.753   0.849    0.760   0.7068    0.7450   0.7551
Lin FT (50/25%)          3        3.8k   0.9992   0.7459   0.703    0.691    0.748   0.844    0.753   0.7294    0.7150   0.7246
Lin (50/25%)             3        3.8k   0.9946   0.7761   0.755    0.714    0.778   0.860    0.793   0.7590    0.6349   0.6462
Lin (50/25%, variant)    3        3.8k   0.9920   0.7771   0.757    0.715    0.779   0.860    0.796   0.7607    0.6167   0.6290
Lin (50/50%)             3        3.8k   0.6139   0.7865   0.778    0.722    0.791   0.859    0.803   0.7778    0.2441   0.2594
Lin (100%)               3        3.8k   0.6339   0.7913   0.787    0.727    0.791   0.861    0.804   0.7665    0.3078   0.3247

MLP (50%)                3      594.4k   0.9996   0.8055   0.829    0.724    0.780   0.864    0.822   0.6744    0.8220   0.8331
MLP (50/25%)             3      594.4k   0.9978   0.8131   0.835    0.731    0.802   0.873    0.830   0.7959    0.6041   0.6189
MLP (100%)               3      594.4k   0.6484   0.8198   0.848    0.738    0.810   0.874    0.838   0.7957    0.3198   0.3407

Tx2 (50%)                3        1.2M   0.9998   0.8149   0.846    0.736    0.810   0.863    0.851   0.6600    0.7218   0.7296
Tx2 (50/25%)             3        1.2M   0.9989   0.8144   0.847    0.735    0.816   0.861    0.854   0.8048    0.4139   0.4380
Tx2 (100%)               3        1.2M   0.6715   0.8174   0.851    0.737    0.812   0.864    0.855   0.7954    0.3165   0.3379

Unf2 (0%)                1      28.5M    0.9999   0.5854   0.474    0.599    0.662   0.684    0.594   0.5065    0.9285   0.9285
Unf2 (50%)               2      28.5M    0.9998   0.8434   0.884    0.760    0.843   0.886    0.878   0.6682    0.8015   0.8105
Unf2 (50/25%)            2      28.5M    0.9987   0.8466   0.887    0.763    0.852   0.890    0.875   0.8588    0.4437   0.4693
Unf2 (50/50%)            1      28.5M    0.6757   0.8534   0.891    0.774    0.859   0.895    0.884   0.8549    0.2951   0.3200
Unf2 (100%)              2      28.5M    0.6493   0.8561   0.892    0.781    0.863   0.895    0.886   0.8295    0.2656   0.2856

s gives the number of seeds. Percentages denote partner removal and, where given, decoys during training. The ﬁrst two rows
compare direct and stored features for the same baseline head. Lig-NT denotes 88 nontrivial ligand pockets, of which 70 were
evaluable. Med is the median per-complex AUROC across three channels. For Unf2 trained without partners the median was 0.8885
with residues pooled and 0.8863 with channels weighted equally. DT measures agreement with the true site in decoy complexes.
DM-all and DM-ni measure responses to decoy contacts over all residues and after excluding interface residues, respectively. A
different tie-breaking rule for three homodimers explains AUROC differences of up to 0.0174 from Table A32.




                                                              74

## Page 75

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table A66: Effect of partner removal on site prediction across 29 evaluations in the expanded panel (n = 256).

                              Training    Intact                     Partner removed                          Decoy present

Conﬁguration              s     Params    Macro    Macro       PPI      Lig   Lig-NT      NA      Med        DT    DM-all    DM-ni

Baseline (direct)         1          —    0.9998   0.5782    0.455    0.574    0.605    0.705   0.580    0.5663    0.8981    0.9014
Baseline (stored)         1        3.8k   0.9998   0.5782    0.455    0.574    0.605    0.705   0.580    0.5662    0.8980    0.9013

Distance (intact)         0          —    1.0000       —        —        —         —       —        —         —    0.3899    0.4269
RSA (partner removed)     0          —    0.5841   0.5841    0.680    0.500    0.499    0.573   0.578    0.5841    0.5918    0.6009
Zero-shot −Cβ10           0          —    0.5871   0.5871    0.710    0.460    0.442    0.591   0.585    0.5871    0.6301    0.6403
Zero-shot +Cβ12           0          —    0.4177   0.4177    0.286    0.550    0.580    0.417   0.419    0.4177    0.3666    0.3565
Zero-shot −HSE-up12       0          —    0.5874   0.5874    0.687    0.477    0.484    0.599   0.587    0.5874    0.6020    0.6117

Geom logreg               3          27   0.6459   0.6459    0.719    0.596    0.657    0.623   0.642    0.6459    0.5154    0.5298
Geom+AA logreg            3          90   0.6608   0.6608    0.728    0.610    0.670    0.644   0.666    0.6608    0.5031    0.5192
Geom+AA MLP               3        4.2k   0.6777   0.6777    0.740    0.630    0.696    0.663   0.687    0.6777    0.5044    0.5225

Lin (0%)                  3        3.8k   0.9998   0.6050    0.471    0.610    0.663    0.734   0.602    0.5952    0.8453    0.8506
Lin FT (50%)              3        3.8k   0.9996   0.7268    0.675    0.676    0.739    0.831   0.733    0.6914    0.7945    0.8044
Lin (50%)                 3        3.8k   0.9990   0.7526    0.720    0.692    0.761    0.846   0.758    0.7077    0.7617    0.7720
Lin FT (50/25%)           3        3.8k   0.9991   0.7421    0.703    0.683    0.757    0.841   0.749    0.7309    0.7354    0.7456
Lin (50/25%)              3        3.8k   0.9944   0.7720    0.755    0.704    0.787    0.857   0.791    0.7587    0.6537    0.6655
Lin (50/25%, variant)     3        3.8k   0.9918   0.7730    0.757    0.705    0.789    0.857   0.792    0.7601    0.6348    0.6477
Lin (50/50%)              3        3.8k   0.6113   0.7824    0.779    0.711    0.800    0.857   0.804    0.7752    0.2639    0.2797
Lin (100%)                3        3.8k   0.6310   0.7872    0.788    0.716    0.800    0.858   0.806    0.7638    0.3290    0.3463

MLP (50%)                 3      594.4k   0.9996   0.8011    0.829    0.718    0.789    0.857   0.820    0.6740    0.8290    0.8399
MLP (50/25%)              3      594.4k   0.9978   0.8075    0.835    0.721    0.810    0.866   0.831    0.7930    0.6182    0.6334
MLP (100%)                3      594.4k   0.6468   0.8140    0.848    0.727    0.818    0.867   0.834    0.7918    0.3392    0.3604

Tx2 (50%)                 3        1.2M   0.9998   0.8085    0.846    0.722    0.818    0.857   0.848    0.6634    0.7369    0.7451
Tx2 (50/25%)              3        1.2M   0.9990   0.8078    0.847    0.720    0.823    0.857   0.850    0.8038    0.4323    0.4565
Tx2 (100%)                3        1.2M   0.6690   0.8119    0.852    0.724    0.819    0.860   0.853    0.7917    0.3322    0.3540

Unf2 (0%)                 1      28.5M    0.9999   0.5800    0.474    0.596    0.672    0.669   0.593    0.5003    0.9313    0.9312
Unf2 (50%)                2      28.5M    0.9997   0.8374    0.884    0.750    0.849    0.878   0.875    0.6636    0.8071    0.8156
Unf2 (50/25%)             2      28.5M    0.9987   0.8406    0.887    0.753    0.857    0.881   0.873    0.8575    0.4575    0.4832
Unf2 (50/50%)             1      28.5M    0.6745   0.8456    0.890    0.761    0.864    0.886   0.883    0.8507    0.3156    0.3418
Unf2 (100%)               2      28.5M    0.6457   0.8480    0.892    0.768    0.868    0.885   0.884    0.8223    0.2909    0.3121

s gives the number of seeds. Percentages denote partner removal and, where given, decoys during training. The expanded panel
includes all 256 complexes deposited after 2024 with less than 30% sequence identity to pretraining proteins. On the expanded and
standard panels, respectively, macro AUROC after partner removal was 0.8480 and 0.8561 for Unf2 trained without partners and
0.5782 and 0.5804 for the baseline head.




                                                                75

## Page 76

HyDeNovo-1.0 Technical Report                                                                                            Hyra Team


Table A67: Paired AUROC differences between site predictors with the partner removed. We report bootstrap
intervals and two-sided Wilcoxon tests for 234 evaluable complexes.

                                      Baseline SiteHead                                           Linear head (0%)

Conﬁguration           ∆AUROC                   95% CI                   p       ∆AUROC                     95% CI                   p

Lin FT (50%)             +0.161          [0.145, 0.177]        7.4×10−36            +0.150           [0.136, 0.165]        5.9×10−36
Lin (50%)                +0.201          [0.185, 0.218]        2.5×10−38            +0.190           [0.174, 0.207]        1.3×10−38
Lin (50/25%)             +0.236          [0.217, 0.255]        1.1×10−38            +0.225           [0.207, 0.244]        5.8×10−39
Lin (50/50%)             +0.253          [0.231, 0.275]        2.4×10−37            +0.242           [0.220, 0.263]        1.6×10−37
Lin (100%)               +0.259          [0.238, 0.281]        4.9×10−38            +0.248           [0.227, 0.270]        3.8×10−38

MLP (50/25%)             +0.304          [0.285, 0.324]        8.2×10−40            +0.294           [0.274, 0.314]        8.4×10−40
MLP (100%)               +0.312          [0.292, 0.331]        8.2×10−40            +0.301           [0.280, 0.321]        9.4×10−40

Tx2 (50/25%)             +0.323          [0.303, 0.342]        9.6×10−40            +0.312           [0.292, 0.331]        7.1×10−40
Tx2 (100%)               +0.324          [0.304, 0.344]        8.3×10−40            +0.313           [0.294, 0.334]        7.0×10−40

Unf2 (0%)                +0.023          [0.006, 0.040]             0.027           +0.012         [−0.004, 0.029]              0.389
Unf2 (50%)               +0.355          [0.336, 0.375]        5.7×10−40            +0.345           [0.324, 0.365]        5.8×10−40
Unf2 (50/25%)            +0.357          [0.337, 0.378]        6.9×10−40            +0.346           [0.326, 0.367]        6.5×10−40
Unf2 (50/50%)            +0.359          [0.338, 0.380]        6.9×10−40            +0.348           [0.327, 0.369]        6.7×10−40
Unf2 (100%)              +0.363          [0.343, 0.384]        7.5×10−40            +0.352           [0.332, 0.373]        7.0×10−40


                        Geometry and amino acid identity (MLP)                      Solvent accessibility (partner removed)

Conﬁguration         ∆AUROC                    95% CI                        p   ∆AUROC                    95% CI                    p

Lin FT (50%)           −0.036       [−0.054, −0.018]                0.0017         +0.057           [0.030, 0.084]          1.5×10−4
Lin (50%)              +0.005         [−0.013, 0.023]                  0.250       +0.097           [0.072, 0.123]         4.2×10−12
Lin (50/25%)           +0.039           [0.023, 0.055]           4.4×10−7          +0.132           [0.107, 0.157]         1.8×10−19
Lin (50/50%)           +0.056           [0.041, 0.072]          1.9×10−12          +0.149           [0.124, 0.173]         7.1×10−23
Lin (100%)             +0.063           [0.048, 0.078]          2.9×10−15          +0.155           [0.132, 0.179]         8.1×10−25

MLP (50/25%)           +0.108           [0.095, 0.121]          4.2×10−30          +0.201           [0.180, 0.222]         1.3×10−33
MLP (100%)             +0.115           [0.103, 0.128]          3.6×10−33          +0.208           [0.187, 0.228]         1.6×10−34

Tx2 (50/25%)           +0.126           [0.112, 0.140]          8.7×10−33          +0.219           [0.199, 0.238]         1.3×10−36
Tx2 (100%)             +0.128           [0.115, 0.141]          1.5×10−33          +0.220           [0.201, 0.240]         7.2×10−37

Unf2 (0%)              −0.174       [−0.193, −0.154]            1.0×10−33          −0.081       [−0.108, −0.053]            5.8×10−9
Unf2 (50%)             +0.159           [0.146, 0.172]          1.8×10−37          +0.252           [0.233, 0.271]         1.6×10−38
Unf2 (50/25%)          +0.161           [0.148, 0.174]          2.5×10−37          +0.254           [0.235, 0.272]         1.8×10−38
Unf2 (50/50%)          +0.163           [0.150, 0.176]          2.5×10−37          +0.255           [0.236, 0.275]         3.7×10−38
Unf2 (100%)            +0.167           [0.154, 0.180]          6.5×10−38          +0.259           [0.240, 0.278]         7.6×10−39

For 234 complexes, each column group gives the mean paired difference in AUROC after partner removal (conﬁguration minus the
indicated reference), 95% bootstrap intervals (10,000 resamples) and two-sided Wilcoxon signed-rank p values. We averaged scores
per complex over three seeds for frozen features and geometric references, two for Unf2 with 50%, 100% or 50/25% training, and one
for the remaining Unf2 conditions and the baseline. Percentages denote partner removal and, where given, decoys. Available
observations cover 193 protein, 102 ligand and 32 nucleic-acid sites. With equal weight for each channel, Unf2 trained without partners
exceeded the baseline by 0.2757.




                                                                  76

## Page 77

HyDeNovo-1.0 Technical Report                                                                                                 Hyra Team



M       Decoder performance, site prediction and model selection

Decoder latency. Table A68 isolates the cost of decoding by comparing implementations on the same
device. The speed-up is relative to simulated W8A8. Table A38 gives the simulated timings and Ta-
ble A42 reports full inference times.

Generation time across methods. For all-atom protein inputs, generation took a mean of 15.9 seconds
per design with HyDeNovo-1.0. The median for PXDesign was 39.8 seconds per design. RFD4-Proteina
High averaged 4.01 GPU-seconds per design across batches. These measurements exclude AF3. Dif-
ferences in equipment, batching and summary statistics preclude a direct comparison of model speed
(Fig. 4c and Supplementary Section N.2).

Table A68: Single-device latency and reconstruction accuracy of the native INT8 decoder (L = 100–1,000).

L (B)       BF16 eager W8A8 simulated INT8 eager INT8 compiled BF16 compiled Speed-up RMSD (Å) Seq. match

100 (4)           13.22       33.48 (2.53×)          21.31      8.61 (0.65×)                 5.27        3.89×       0.0035       100.0%
200 (4)           13.77       35.34 (2.57×)          21.67      6.10 (0.44×)                 5.21        5.79×       0.0036       100.0%
400 (4)           13.96       36.19 (2.59×)          21.88      9.66 (0.69×)                 7.47        3.75×       0.0115       100.0%
600 (4)           18.52       35.73 (1.93×)          21.98     12.78 (0.69×)                10.39        2.80×       0.0047       100.0%
800 (2)           14.42       35.63 (2.47×)          21.84     10.49 (0.73×)                 8.07        3.40×       0.0053       100.0%
1,000 (2)         18.85       33.61 (1.78×)          21.24     12.84 (0.68×)                10.59        2.62×       0.0056       100.0%

Latency in milliseconds for a single device at chain length L and batch size B. The native kernel combines packed INT8 weights, a
single-pass Triton quantizer for activation rows and INT8 matrix multiplication in 136 linear layers (127.6 million parameters). Decoder
storage fell from 488.90 MiB in the reference implementation to 124.54 MiB with INT8 packing, a reduction of 74.53%.
Latency ratios in parentheses use eager BF16 as the reference. Speed-up is the ratio of simulated W8A8 latency to compiled INT8
latency. Compiled INT8 took 1.17–1.64 times as long as compiled BF16. Coordinate RMSD and sequence agreement compare the
native INT8 implementation with BF16.



Table A69: Independent SiteHead branch on 170 post-2024 complexes. The maximum change in generator
features was 0.0.

Prediction branch (n = 170)                 Intact     Removed            PPI         Lig           NA    Decoy True       Decoy Misﬁre

Baseline head                              0.9994         0.5477      0.4415      0.5135      0.6880             0.5306            0.9208
Partner removal (50%, no decoys)           0.9992         0.8219      0.9130      0.6300      0.9228             0.7223            0.8472
Mixed training (50/25%)                    0.9974         0.8275      0.9142      0.6423      0.9260             0.8059            0.5112
Mixed training, independent replicate      0.9964         0.8209      0.9164      0.6234      0.9228             0.8040            0.5182
Partner removal (100%)                     0.6209         0.8368      0.9193      0.6675      0.9236             0.8102            0.4166

Intact and Removed give macro AUROC before and after partner removal. PPI, Lig and NA show the three channels after removal.
Mixed training used 50% partner removal and 25% decoys. The 55 MB prediction branch left the frozen generator features unchanged
(maximum absolute difference 0.0). Across 170 post-2024 complexes, the branch with mixed training raised macro-average AUROC
after partner removal by +0.2798 and achieved 0.9974 on intact complexes. The AUROC for identifying non-interacting decoy surfaces
fell from 0.9208 to 0.5112, close to the chance value of 0.50.




                                                                   77

## Page 78

HyDeNovo-1.0 Technical Report                                                                                               Hyra Team


Table A70: Model selection across four tasks. Boltz-2 evaluated 92 designs per conﬁguration (736 predictions).
The selected model (row 7) generated the 33,600 designs in Table 2.

Training condition                         Nanobody (n = 40)              DNA (n = 24)         PPI (n = 16)           Monomer (n = 12)
Row      Model               Update       Hits           taRMSD           Hits     ipAE      ipTM      Outside         Passes (outside)
   1     No MPT                    0      0/1                44.4        20/24      0.88     0.589          50.0%              10/12 (2)
   2     MPT variant              75      0/2                37.5        20/24      1.10     0.792          56.2%               9/12 (2)
   3     MPT                      50      0/1                37.5        21/24      1.01     0.885          56.2%              10/12 (2)
   4     MPT                     100      0/3                31.7        23/24      0.87     0.820          56.2%               9/12 (2)
   5     MPT                     150      1/2                29.0        22/24      0.80     0.811          56.2%              10/12 (2)
   6     MPT                     200      1/2                39.3        22/24      1.05     0.763          62.5%              10/12 (3)
   7     HyDeNovo-1.0            250      1/3                41.3        23/24      0.66     0.777          81.2%              11/12 (3)
   8     MPT                     350      0/1                39.1        24/24      0.79     0.640          81.2%              12/12 (3)
Selection. The eight conﬁgurations comprise the model before MPT (row 1), a variant with a higher weight on the supervised term
(row 2) and six points in a 350-update MPT run (rows 3–8). We selected the exponential moving average of the parameters at update
250 (row 7, SHA-256 preﬁx 6f27b17ced99) based on performance across the four tasks. The available validation records do not specify
a composite score. At update 250, median DNA ipAE was lowest and one nanobody met the tighter thresholds. At update 350, no
nanobody met them, although one more DNA design and one more monomer passed.
Readouts. Nanobody counts use paired limits on taRMSD and minimum ipAE (2 and 5 Å, then 4 and 6 Å). Both limits must be met.
DNA hits require ipTM ≥ 0.60 and self-consistency RMSD ≤ 2 Å. The same RMSD cutoff applies to monomers. Nanobody taRMSD
(Å), DNA minimum ipAE (Å) and PPI ipTM are medians. Outside gives the fraction of PPIs and, in parentheses, the number of passing
monomers with H < 45% or E ≥ 8%. This composition test differs from the fold classiﬁcation in Table 10.
Nanobody comparison. In a separate AF3 comparison, 5/160 designs from row 7 and 3/160 from row 5 met both limits (taRMSD
≤ 2 Å and minimum ipAE ≤ 5 Å). Under the stricter criterion in Table A20, none of the 160 HyDeNovo-1.0 designs passed.


Table A71: Boltz-2 scores for cognate and shufﬂed DNA and AF3 monomer fold composition by length
(L = 100–800).

Subset                                               n              Cognate                       Decoy             ∆ipTM   Wilcoxon p

Boltz-2 Duplex-DNA Cognate vs. Altschul-Erickson GC-Matched Shufﬂed Decoys (2 decoys/design)
Balanced top-30 (No MPT)                            30               0.9084                       0.9099       −0.0015             0.208
Balanced top-30 (HyDeNovo-1.0)                      30               0.9175                       0.8989       +0.0186             0.013
Unﬁxed, AF3 min ipAE ≤ 3 (No MPT)                   37               0.9110                       0.8992       +0.0118             0.065
Unﬁxed, AF3 min ipAE ≤ 3 (HyDeNovo-1.0)             57               0.9176                       0.8928       +0.0248        5.39×10−4

AF3 monomer diversity by length (24 designs per condition and length)
Length                                               n      No MPT passes         HyDeNovo-1.0 passes               Other           All-α

Monomer L100                                        24               23 / 24                      22 / 24           3→8         21 → 16
Monomer L150                                        24               23 / 24                      23 / 24           6→7         18 → 17
Monomer L250                                        24               21 / 24                      16 / 24       6 → 12          18 → 12
Monomer L400                                        24               17 / 24                      13 / 24       6 → 11          18 → 13
Monomer L500                                        24               16 / 24                      16 / 24       4 → 17           20 → 7
Monomer L600                                        24               16 / 24                      19 / 24       7 → 17           17 → 7
Monomer L700                                        24               19 / 24                      13 / 24       8 → 14          16 → 10
Monomer L800                                        24               14 / 24                      13 / 24       4 → 13          20 → 11

Only unﬁxed DNA designs with AF3 minimum ipAE ≤ 3 Å were eligible. We compared cognate ipTM with the mean for two shufﬂed
controls per design. Columns 3–5 give group means. The top 30 in each group had the highest AF3 ipTM. One-sided paired Wilcoxon
tests compare cognate and shufﬂed scores within each group. Two-sided Mann–Whitney tests compare differences between groups
(p = 0.311 for the top 30 and p = 0.239 for all eligible designs). These exploratory tests use individual designs from three DNA tasks as
observations.
All-α requires H ≥ 35% and E < 5% for the helix and sheet fractions. Other includes all remaining designs. Arrows run from No MPT to
HyDeNovo-1.0 (24 attempts per length in each group). Of the 44 and 99 designs outside the class, 39 and 66 passed, respectively.




                                                                    78

## Page 79

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team


Table A72: Predictor agreement, structural similarity and sequence scores by HyDeNovo-1.0 cohort. Panels A
and B describe selected complexes. Panel C reports separate samples of structures and sequences. Sample sizes
vary by analysis. Dashes indicate unavailable comparisons.

A   Interface conﬁdence and structural agreement across 309 complexes
Cohort                     n                      Median ipTM                                       Median RMSD (Å)
                                     Mol-1          Protenix           Boltz-2          Mol-1 binder                    AF3 target
PPI backbone             48          0.223              0.138            0.386                     0.59                        0.59
PPI all-atom             48          0.247              0.153            0.319                     0.76                        0.60
OOD25 PPI                60          0.233              0.190            0.243                     1.13                        0.51
PPI decoys               24          0.230              0.146            0.253                     0.62                          —
SM-77                    60          0.948              0.938            0.951                     0.39                             —
OOD25 ligands            40          0.976              0.969            0.965                     0.37                             —
Fixed DNA                11          0.821              0.920            0.881                     0.53                             —
Unﬁxed DNA               18          0.914              0.921            0.907                     0.44                             —
Mol-1-base and Protenix v0.5.0 each scored 39 of 40 OOD25 ligand complexes, excluding macrocycle A1EMZ. Boltz-2 scored 52 of 60
SM-77 complexes. Eight had unsupported iron or haem groups. All other entries in panel A use the full cohort. Boltz-2 reports ligand
ipTM for the two small-molecule cohorts and complex ipTM elsewhere. Binder and target RMSD assess each chain separately. AF3
target RMSD was below 2 Å for 95.8%, 93.8% and 98.3% of the ﬁrst three cohorts, respectively.

B   Protein interfaces across predictor conﬁgurations
                                   Protenix-mini v0.5.0 ipTM                                       AF2-IG Multimer
Cohort                   Default             Template           Paired ∆              Scored              ipTM        ipAE < 10 Å
PPI backbone               0.149                0.804             +0.594               41/48          0.805                  58.5%
PPI all-atom               0.141                0.705             +0.484               40/48          0.775                  60.0%
OOD25 PPI                  0.173                0.918             +0.680               60/60          0.863                  83.3%
PPI decoys                 0.130                0.149             +0.008               20/24          0.110                   0.0%
Both Protenix-mini conﬁgurations scored all 180 PPI complexes (360 predictions). The conﬁgurations differ in weights and template
use. We report median ipTM and the median within-pair difference. Across the three cohorts with intended partners, all two-sided
Wilcoxon p values were below 2.3 × 10−8 (p = 0.790 for decoys). Median target RMSD for backbone inputs was 14.57 Å by default
and 0.29 Å with the template conﬁguration.
AF2-IG required single-chain targets and scored 161 of the 180 complexes. Multichain targets H1, VEGFA, IL17A and TNFα were
excluded. The last column uses scored complexes as the denominator. Nineteen complete pairs contributed to the AF2-IG comparison
in Table 5.

C   Similarity to known structures and sequence pseudo-perplexity
                                       Foldseek against PDB40                                        Pseudo-perplexity
Cohort                    n        qTM          < 0.5         < 0.7        Identity            n     ESMC-6B           ESM2-650M
PPI backbone            48         0.528       47.9%         91.7%          14.7%          40                4.81              5.54
PPI all-atom            48         0.509       50.0%         85.4%          13.8%          40                5.13              6.24
OOD25 PPI               60         0.461       61.7%         95.0%          14.0%          40                5.66              6.24
SM-77                   60         0.441       68.3%         98.3%          15.4%          40                3.47              4.19
OOD25 ligands           40         0.455       72.5%          100%          15.0%          40                3.46              4.00
M-CSA                   36         0.336       97.2%          100%          14.4%          36                4.70              5.76
Fixed DNA               11         0.451       72.7%          100%          27.8%          11                4.75              5.90
Unﬁxed DNA              18         0.466       77.8%          100%          18.0%          18                5.45              6.20
Overall                321         0.452       65.7%         95.3%          15.0%         265                4.60              5.46
Foldseek searched 298,252 non-redundant PDB40 chains (3Di+AA, sensitivity 9.5, exact TM-score). We report medians for the
query-normalized TM-score (qTM), sequence identity and masked-marginal pseudo-perplexity. Lower pseudo-perplexity indicates
closer agreement with the language model (mean 4.78 for ESMC-6B and 5.56 for ESM2-650M). Restricting references to entries before
2024 left the overall qTM median and both threshold fractions unchanged. Median sequence identity was 14.9% under that restriction.




                                                                79

## Page 80

HyDeNovo-1.0 Technical Report                                                                Hyra Team



N    Additional model and evaluation details

N.1 Molecular representation and model training

Tokenizer architecture. The 257.2 million-parameter tokenizer uses a symmetric transformer encoder
and decoder (12 and 12 layers, width 768, 12 attention heads). Inputs include atom37 heavy-atom coor-
dinates, atom masks, bonds and 147 molecular classes. The encoder predicts µ and log σ per channel.
We sample z = µ + σ ⊙ ϵ with Gaussian noise ϵ. The held-out tokenizer set spans ﬁve polymer classes
(165,920 tokens, 1,460,084 heavy atoms). We evaluated non-polymer ligands separately in 108 complexes
with 25,367 protein tokens. All 5,151 ligand tokens bypassed the residue representation, preserving co-
ordinates and all 5,149 bond lengths exactly. The unused decoder output for these tokens had a median
error of 9.35 Å (Table A63).

Teacher alignment. Boltz-2 (32 Pairformer blocks) provided training signals for all tokens and ESM2-
650M for protein tokens only (type zero). We applied masked layer normalization and centred features
within each complex to reduce anisotropy. Cosine and pairwise distance-matrix terms used margins
of 0.25 and 0.25, respectively. Teacher weights varied within [0.45, 0.55]. The overall alignment weight
reached 0.1 after 500 warm-up steps. We trained in BF16 for 100 epochs with a global batch of 1,024.
Across 88,636 sampled tokens, the fraction of variance attributed to signal rose from 27.7% to 86.4%.
Linear-probe R2 increased by factors of 39.6 for Boltz-2 and 7.9 for ESM2-650M. The aligned BF16 tok-
enizer recovered 99.78% of residue identities. Relative changes in posterior-mean RMSD were −19.7%
for noncanonical residues and −14.0% for glycans. Errors rose for canonical amino acids (+8.2%), DNA
(+20.6%) and RNA (+14.5%), although nucleic-acid sequence recovery improved. Changes in nucleic-
acid geometry may reﬂect the shared bottleneck, structural supervision of all tokens or differences in
training duration (Appendix G).

Numerical precision and ﬂow loss. W8A8 quantization-aware training (QAT) covered 272 of 278 lin-
ear layers (99.2% of parameters). Signal accounted for 86.1% of variance. Relative to the unaligned
tokenizer, amino-acid RMSD with W8A8 changed by −24.9%, and the W4A16 branch changed aggre-
gate INT4 RMSD by −66.0%. Tables 1 and A36 report the absolute errors.
In the matched 600-step comparison, backbone and latent losses changed by −14.5% and −17.6% with
W8A8, and by −14.1% and −17.8% with BF16. With W8A8, the signed-volume loss fell by a factor of
7.1. Insertion accuracy changed by +36.9% over the ﬁnal interval and +50.6% at the speciﬁed endpoint.

Decoder calibration. We calibrated 136 decoder layers with INT8 stochastic rounding followed by
round-to-nearest-even (RTNE) rounding. We measured the effect of calibration after quantization
against a reference tokenizer trained for 10,000 W8A8 updates (Table A37). All 347 encoder tensors
remained unchanged. The maximum absolute change across 352 decoder tensors was 0.099063.
On the polymer holdout, stochastic BF16 reconstruction gave an aggregate RMSD of 0.1188 Å and an
amino-acid RMSD of 0.1080 Å. The corresponding aggregate RMSD in W8A8 was 0.1230 Å. Posterior-
mean errors changed little overall but rose slightly for DNA and RNA (Table A37). On the separate
ligand panel, median protein RMSD fell from 0.1648 Å to 0.0769 Å in BF16 and 0.0812 Å in W8A8 (dif-
ference +0.0043 Å). Most of the reduction came from generated designs. In native post-2024 PDB com-
plexes, the median fell from 0.2146 to 0.2094 Å.

Residue and pair features. The latent interface reverses standardization before decoding using
µ0 , σ0 ∈ R32 . In the 213.8 million-parameter generator, even blocks combine residue projections as
pi ⊙ p j + ai + a j . Incoming and outgoing triangular updates and a gated SwiGLU transition precede
modulation h ⊙ (1 + tanh γc ) + β c , where h is the pair feature and c the condition. Odd blocks use
bidirectional row and column attention. The gate 1 + tanh Wg (c) scales the result before residual
addition, pair-biased AdaLN-Zero attention and SwiGLU. Two zero-initialized skip connections restore
the initial condition embeddings midway and before the output heads. The distogram head uses 40
distance bins.
Embeddings for 5,120 functional classes enter both the residue and conditioning streams. Conditioning
dropout during training supports classiﬁer-free guidance. FuncHead uses four attention heads. Of
the four SiteHead channels, we evaluated protein interfaces, ligand pockets and nucleic-acid binding,
excluding metal or catalytic contacts. We trained a separate 55 MB branch on examples with the partner
present, removed or replaced by a rigid-body decoy. The maximum change in features of the frozen
generator was 0.0.


                                                  80

## Page 81

HyDeNovo-1.0 Technical Report                                                                    Hyra Team



Training and preference data. We trained the ﬂow model with GroupedMuon and Adam. During
pretraining, the distogram weight rose from 1.0 to 6.0. At 640 tokens, context extension included FP8
E4M3 QAT with stochastic rounding followed by RTNE calibration (Appendix H).
For the initial round of preference training after context extension, we scored on-policy pairs from the
generator with Boltz-2, AlphaFold2 with an initial guess and Protenix (Chen et al., 2025). Curated off-
policy trajectories accounted for 28.0% of the sampling weight. Over 200 updates, we sampled each on-
policy pair 67.6 times on average (120 for monomers and 90 for DNA). Table A46 describes the preference
data and gaps in score coverage.
We chose 200 alignment updates, including 30 warm-up updates, based on energy, force, inverse-folding
likelihood, sequence perplexity and functional predictions. The extended schedule was an alternative to
standard alignment. It differed in duration, warm-up (50 updates), learning rate (1.5 × 10−5 ) and both
loss weights (β = 2.0, αRPO = 0.25).

Multimodal preference training. The second round (MPT) began with the exponential moving aver-
age (EMA) of the generator parameters after standard alignment. After exclusions, the preference set
comprised 1,297 pairs from 1,279 distinct structures across 126 tasks. It included nanobody CDR1–3
inpainting (478 pairs, 32% sampling weight), matched and shufﬂed duplexes (266, 24%), balanced sec-
ondary structures with explicit prompts removed (115, 18%) and replay across ﬁve modalities (438, 26%).
We updated all generator parameters for 350 steps using Flow-DPO with the supervised RPO term, a
learning rate of 1.2 × 10−5 , β = 2.0 and αRPO = 0.30. Based on validation across four tasks, we selected
the EMA parameters at update 250 for HyDeNovo-1.0 across all tasks (Table A70, row 7).

N.2 Benchmark cohorts, uncertainty and predictor coverage

Reference methods. For pocket design (Table 2), HyDeNovo-1.0, BoltzGen, RFdiffusion3 and the
DISCO generator (Rector-Brooks et al., 2026) use unﬁxed ligand coordinates. Proteina-Complexa (Didi
et al., 2026) and ODesign (Zhang et al., 2025) use ﬁxed coordinates. We group methods that use search
or optimization, including Protein-Hunter (Cho et al., 2025), separately.

Uncertainty across targets. For all-atom protein inputs, HyDeNovo-1.0 had a higher conﬁrmed pass
rate than RFD4-Proteina High, BindCraft, BoltzGen, Proteina-Complexa and RFdiffusion3. All ﬁve dif-
ferences remained signiﬁcant after Holm correction (Table A4). Table A75 documents the checks on
protein targets. For ligands, the difference from RFD4-Proteina High was signiﬁcant after correction
only under DISCO. On M-CSA, the difference from RFD4-Proteina High was 0.3 percentage points
(adjusted p = 0.8013). The differences from AlphaProtein-novo (Wu et al., 2026), RFdiffusion3 and
RFdiffusion2 (Ahern et al., 2026) were larger.

Cluster yield. With backbone and all-atom protein inputs, HyDeNovo-1.0 yielded 16.9 and 16.3 dis-
tinct passing clusters per 100 attempts under the local criteria (Table A5). Published yields for RFD4-
Proteina High were 10.6 and 9.6, respectively. The local screen includes binder side chains in the RMSD,
whereas Table 2 uses only the binder backbone. For ligands, the local and public protocols agreed on
every classiﬁcation. The difference in yield per 100 attempts relative to RFD4-Proteina High was 0.06
clusters under the strict criterion and 2.3 under DISCO (Table A76). Yields varied with the clustering
procedure and across targets (Tables A3 and A47).

Generation time. Across 4,800 attempts with all-atom protein inputs, HyDeNovo-1.0 took 15.9 sec-
onds per design on average. For PXDesign, the median was 39.8 seconds across 12 attempts per target.
RFD4-Proteina High averaged 4.01 GPU-seconds for generation and 2.88 for AF3 per attempt across
batches. With backbone input, RFD4-Proteina Search used 62.69 and 2.88, respectively, including esti-
mates of generation time for 20 of 4,800 attempts. BoltzGen, Proteina-Complexa and RFdiffusion3 also
reported shorter times than HyDeNovo-1.0. Differences in equipment, workload, batching and sum-
mary statistics preclude a direct comparison of speed.
For BindCraft, we counted both retained candidates and all attempts (Table A7). Local RFdiffusion3
tests of protein interfaces, ligand pockets and monomers used one sequence per backbone (Tables 4
and A14).

Temporal holdout. Protein targets released between February and December 2025 shared less than
30% sequence identity with pretraining chains by MMseqs2. Ligands released from February 2025 to
September 2026 had a maximum Morgan ﬁngerprint Tanimoto similarity below 0.50 to training ligands
(RDKit). Of these ligands, 20 were released in 2026. We applied no sequence ﬁlter to the protein partners
in the ligand panel. Excluding 5 proteins and 3 ligands released before July 2025 left 52 targets. Table A16


                                                    81

## Page 82

HyDeNovo-1.0 Technical Report                                                                  Hyra Team



distinguishes all attempts from supported and scored subsets. Rejections for unknown residues count
as failures (Tables A39 and A62).

Predictor coverage. On the temporal panel, Promera (2606) (Promera Authors, 2026) used a tem-
plate and a single sequence. Its recommended inputs include deep alignments for non-binder chains.
OpenDDE-v2 (Aureka Research, 2026) ran without MSAs, templates or TFG. Neither produced a
passing protein interface under these conditions.
On the separate ablation panel (Table 6), Promera covered proteins and DNA only (199 cases).
OpenDDE-v2, ESMFold2.1, Mol-1-base and Protenix-v1.0.0 each scored 292 cases. SimpleFold2-3B,
which omits Pairformer and triangle updates, scored 294, including all 40 temporal ligand designs.
ESMFold2.1 gave similar results on a stratiﬁed sample covering every community protein target with
a passing design (Table A55). Table A54 lists exclusions for metal ions and macrocycles. ESMFold2.1
used a retrained conﬁdence head and a September 2021 cutoff. Protenix-v1.0.0 had a 30 September 2021
cutoff. ESMFold2.1 and Promera use the MIT licence, and Protenix-v1.0.0 and Mol-1-base use Apache
2.0.

Partner discrimination. In the ablation panel, Boltz-2 interface conﬁdence distinguished intended pro-
tein partners from decoys with an AUROC of 0.667 (one-sided paired Wilcoxon p = 0.0224, Table A56).
For duplex DNA, target-aligned RMSD separated cognate from shufﬂed duplexes more consistently
than interface conﬁdence did. Boltz-2 assigned high conﬁdence even to wild-type proteins paired with
altered duplexes. Both Boltz-2 and Protenix v0.5.0 contributed to preference labels (Table A60). The
exploratory OpenBind-BC1 analysis covered 10 of 400 targets. Of 160 designs, 132 passed the Boltz-2
criterion (Table A62).

Stereochemistry and conformational variation. Across three ligand cohorts without MPT, 74.0% to
92.5% of unrelaxed complexes passed all PoseBusters v2 checks using formal bond orders (Buttenschoen
et al., 2024). Most failures involved short protein–ligand distances. Generated structures retained the
predominant ligand stereoisomer more often than AF3 refolds. Non-polymer ligands bypass the au-
toencoder. Across eight cohorts, most backbone conformations lay in favoured Ramachandran regions
despite residual bond-length deviations and intrachain clashes (Tables A58 and A59).
In BioEmu2 ensembles (Microsoft Research, 2026), four of ﬁve monomers and three of ﬁve isolated
binders had median RMSD below 2 Å from the design. Cropped receptors varied substantially without
partners or MSAs (Table A61).

Structural and sequence comparisons. Tables A48–A52 describe designs generated without MPT. The
RDKit proximity-bond test complements the formal bond-order analysis. At 1,000 residues, the topology
survey included 17 chains and Boltz-2 refolding covered 16 (Table A50 and Appendix C).
Across 336 PDB40 searches, the choice of alignment method affected similarity estimates (Table A51).
For all-atom protein inputs, the share of designs with a best query-normalized TM-score below 0.5 fell
from 56.7% with 3Di+AA to 8.3% with TM-align-fast. Restricting PDB40 to pre-2024 entries left the
3Di+AA estimates unchanged to four decimal places.
We compared masked pseudo-log-likelihoods from HyPLM-MoE-3B (1.005 trillion amino acids, context
length 8,190) and ESM-2 650M against the ﬁrst 60 eligible native chains in the temporal PDB test set. Both
models gave ligand pockets the scores closest to native chains, followed by catalytic scaffolds, protein
interfaces and duplex-DNA binders.

N.3 Physical diagnostics, candidate selection and matched comparisons

Physical and sequence measures. We measured inverse-folding negative log-likelihood, language-
model perplexity and structural properties across 11 training conditions. For nine conditions, we also
measured Fmax for GO molecular function and EC classiﬁcation (Appendix E). The predicted interaction
energy ∆Ebind is distinct from binding free energy. With the designed heavy atoms ﬁxed, we calculated
the 95th percentile of heavy-atom forces. The median across complexes was 4801.6 times as high under
extended alignment as under standard alignment.

Decoder calibration. In the paired comparison, decoder calibration changed median ligand interac-
tion energy by −44.38 kcal/mol. DNA backbone RMSD decreased, as did the fraction of ligand poses
passing the strict screen (Table 8). In the AF3 comparison, the calibrated decoder gave a PPI pass rate
of 31.3% after 100 alignment updates and 27.1% after 200. At 200 updates, calibration changed the raw
clash rate from 0.0068% to 0.0076% (Table A27).


                                                   82

## Page 83

HyDeNovo-1.0 Technical Report                                                                 Hyra Team



Decoder latency. Both tests measured decoding time alone after 60 ﬂow steps. For chains of 100–800
residues at batch size one, simulated INT8 quantization around BF16 matrix multiplications in PyTorch
increased latency by a factor of 2.52–2.73. BF16 decoding took 21.9–25.5 ms and simulated quantization
took 59.4–64.2 ms (Table A38).
The native implementation used batches of two or four, depending on chain length. Its 136 linear layers
(127.6 million parameters) combined packed INT8 weights, dynamic row-wise scaling of activations in
a single Triton pass and INT8 matrix multiplication. For chains of 100–1,000 residues, compiled INT8
latency was 6.10–12.84 ms. Compiled INT8 took 0.44–0.73 times as long as eager BF16 and ran 2.62–
5.79 times faster than simulated quantization. Dynamic scaling added overhead for small matrices.
INT8 took 1.17–1.64 times as long as compiled BF16. Coordinate RMSD ranged from 0.0035 to 0.0115 Å
relative to BF16 and from 0.0038 to 0.0116 Å relative to simulated W8A8 (Table A68).

Selection and evaluation. For 128 designs across 8 protein targets, the ﬁrst analysis used the same
predictors for ranking and evaluation. In this setting, 75.0% of candidates selected by reciprocal-rank
fusion (RRF) met the consensus criterion at K = 16. Boltz-2 alone gave 63.2% at K = 8 and 62.5% at
K = 16, a difference within subsampling variation (Table A26).
When we reserved AF2-IG for evaluation, combining structural, sequence and force-ﬁeld scores reduced
the pass rate from 75.0% to 37.5%. Physical ﬁltering left the selections unchanged because the top-ranked
structures were clash-free. The ﬁltered designs passed at rates of 75.0% with AF2-IG and 68.7% with
Boltz-2 as separate evaluators. In each case, 100.0% met the physical criteria (Tables A28 and A29).
For SM-64 (4 ligands, K = 4), Protenix (Chen et al., 2025) contributed to both selection and scoring. The
fraction meeting both geometric and physical criteria was 88.6% for Protenix alone, 92.8% for continu-
ous RRF and 96.5% with physical ﬁltering. With ﬁltering, 99.95% met the physical criteria. When no
candidate met all thresholds, we retained the one with the highest structural score (Table A28).
On the temporal holdout, we combined Protenix-v1.0.0 with ESMFold2.1 for proteins and Boltz-2 for
ligands (Table 9). With six candidates per target, 60.0% of protein and 50.0% of ligand selections passed
AF3 evaluation. These rates were 3.18 and 2.25 times those for individual RFD4-Proteina Medium de-
signs, respectively. Both the generator and sampling depth differed.

Secondary structure. We used the same AF3 settings for designs generated with and without MPT.
The fractions of residues in helices (H) and sheets (E) deﬁne the all-α (H ≥ 35% and E < 5%) and
all-β (E ≥ 20% and H < 15%) classes. Designs outside the all-α class include mixed, coil-rich and all-β
structures. Section 3.3 and Tables A48, A50 and A70 specify the thresholds for their separate composition
measures.
Of 30 ligand targets, the number with at least one strict pass rose with MPT from 18 to 20. For protein
interfaces, 45.56% of HyDeNovo-1.0 designs passed backbone scoring. Median binder self-consistency
RMSD fell from 1.33 to 1.05 Å. The share outside the all-α class rose from 50.0% to 76.3% among passing
interfaces and reached 48.9% among passing monomers (Table 10).

Nanobody geometry. Across 40 antigen–scaffold pairs (160 attempts per condition), MPT increased
the number of designs with backbone RMSD ≤ 2 Å from 1 to 15. With the minimum interchain predicted
aligned error (ipAE) limit relaxed to 5 Å, counts at target-aligned RMSD (taRMSD) ≤ 2 Å rose from 0 to
5 (3.125%). At taRMSD ≤ 5 Å, counts rose from 1 to 9 (5.625%). The share with chain-pair ipTM ≥ 50
rose from 4.375% to 10.625%.
No design met the strict 2 Å limits for both taRMSD and minimum ipAE. One had a taRMSD of 1.59 Å
and a minimum ipAE of 2.65 Å. Another had a minimum ipAE of 1.96 Å and an ipTM of 79, but a
taRMSD of 2.92 Å.

Duplex DNA. Among 150 designs with unﬁxed DNA, the count with minimum ipAE ≤ 1.5 Å rose
from 4 to 10. Predicted binder foldability rose from 86.0% to 96.0% and median ipTM from 52.5 to 60.5.
Across ﬁxed and unﬁxed DNA, the strict pass rate remained 2.03%. Displacement along the repeating
grooves of B-DNA and the absence of ﬁxed-coordinate DNA templates may contribute to this discrep-
ancy.
For each unﬁxed design with AF3 minimum ipAE ≤ 3 Å, we compared the Boltz-2 ipTM of the cognate
duplex with the mean for two GC-matched decoys from Altschul–Erickson dinucleotide shufﬂing. AF3
reports ipTM on a 0–100 scale and Boltz-2 on a 0–1 scale. The AF3 criterion identiﬁed 37 designs without
MPT and 57 with MPT. The mean differences favouring the cognate duplex were +0.0118 (p = 0.0647)


                                                   83

## Page 84

HyDeNovo-1.0 Technical Report                                                                     Hyra Team



and +0.0248 (p = 5.39 × 10−4 ), respectively. Among the 30 designs per group with the highest AF3
ipTM, the mean differences were −0.0015 (p = 0.208) and +0.0186 (p = 0.0128). We used one-sided
paired Wilcoxon tests within cohorts and two-sided Mann–Whitney tests between cohorts (Table A71).

N.4 Functional readouts and structural examples

Evaluation panels. All methods could process the 240 held-out complexes in the standard panel (Ta-
ble A32). The expanded panel included 16 additional complexes. All 29 evaluations used the same
contact labels. For each protein, both the labels and the coordinates came from the intact complex.
Removing the partner retained the bound conformation. Prediction from independently determined
unbound structures remains untested. We evaluated the original SiteHead directly and with stored
features (Tables A65 and A66). Training and validation used complexes available by 31 December 2023.
Changing the tie-breaking rule for three homodimers shifted AUROC by at most 0.0174. Direct inference
and evaluation on stored features agreed within 0.0003 AUROC across channels.

Site prediction after partner removal. For nucleic-acid sites, the area under the precision–recall curve
was 0.1781 at 7.92% prevalence. The signal persisted with stochastic encoding. For Unf2 (100% partner
removal, ﬁnal two blocks unfrozen), median per-complex AUROC was 0.8885 after pooling residues
across site types and 0.8863 after averaging the three channels. On the nontrivial ligand subset, pooled
AUROC was 0.8630. Across 234 eligible complexes, the mean paired difference from the original head
was +0.3631 (95% bootstrap CI 0.3427 to 0.3840, two-sided Wilcoxon p = 7.52 × 10−40 , Table A67).
With each channel weighted equally, the AUROC gain over the original head was +0.2757. In Fig. 10b,
retraining the linear head (+0.0267) and omitting partners during training (+0.1842) together accounted
for 76.5% of that gain. Increasing head capacity added +0.0285 and updating two blocks added +0.0363.
With 50% partner removal, linear heads trained from scratch outperformed heads initialized from the
original weights both with and without 25% decoys. With 25% decoys, AUROC fell at the decoy surface
but remained high for intact complexes. We used the same decoy placement procedure in training and
testing, so the result may depend on that procedure (Table 12).
The separate prediction branch used Unf2 with 50% partner removal and 25% decoys. Relative to the
original head, AUROC changed by +0.2798 after partner removal, +0.2753 for the true site with a decoy
present and −0.4096 for the decoy surface. Table A69 also reports the branch trained with all partners
removed.

Guidance and annotation. Conditioning dropout allows the model to estimate velocities with and
without a functional prompt f . At guidance weight w, the resulting velocity is
                                                                  [                                        ]
                    vcfg ( xt , t, c, f ) = vθ ( xt , t, c, ∅) + w vθ ( xt , t, c, f ) − vθ ( xt , t, c, ∅) .
As w rose from 0.0 to 2.5, the mean probability of the requested term changed by +62% relative to its
initial value. Its median rank changed from 141.5 to 136.5 among 5,120 terms. At w = 2.5, mean proba-
bility reached 0.1 for 3 of 12 terms and 0.5 for none (Tables A34 and A35). For 7N5U, FuncHead assigned
99.03% to DNA binding (GO:0003677) and 95.98% to the homeodomain-like superfamily (IPR010982).

Examples generated without MPT. Figure 12 reports lengths and Boltz-2 scores for the two cropped
assemblies, M0630 and long monomers. With both partners present, predicted contacts clustered at
the Der f 21 and BBF14 interfaces. Protenix target-aligned RMSDs were 0.057 Å for IAI and 0.133 Å for
OQO. The M0663 ribokinase scaffold (1RK2) contains a 4-residue motif, ADP and ribose. AF3 predicted
an all-atom motif RMSD of 0.35 Å, backbone RMSD of 0.62 Å, minimum interchain predicted aligned
error of 1.03 Å and pLDDT of 96.6, with no clashes. For the 350-residue DNA binder, the backbone and
target-aligned RMSDs were 0.62 and 3.16 Å, respectively. In 7N5U, side chains lined the DNA groove
and backbone RMSD was 0.42 Å.

N.5 Limits of coverage

The novelty analysis used PDB40. It did not include exhaustive searches of PDB100 or the AlphaFold
Protein Structure Database. Access restrictions excluded Protenix-v2, AnewFold, OpenFold3 and
OpenBind-0 from the predictor comparison. CASP17 experimental coordinates were unavailable. The
model lacks native support for head-to-tail covalent closure of cyclic peptides. Antibody interfaces
contributed to training (Table A45), but we did not isolate the effects of broader antibody coverage,
ﬁxed-context nucleic acids or larger protein language model teachers.



                                                     84

## Page 85

HyDeNovo-1.0 Technical Report                                                                                         Hyra Team



O     Public benchmark and matched local comparison

O.1 Reference data and scoring criteria

We used the RFD4-Proteina benchmark explorer released with the 21 October 2026 manuscript. We
matched its 3,073 public records by method, protocol, input, criterion and target, counting each target
once per endpoint within each setting. Tables 2 and A6 cover 56 settings and 2,451 records. Table A73
lists the remaining 14 settings and 622 records.
We retained the published RFD4-Proteina labels for one-shot generation (Low, Medium and High) and
search (RFD4-Proteina Search). For some ligand and catalytic tasks, the identiﬁers for RFD4-Proteina
High include medium, but their records and timings differ from those for RFD4-Proteina Medium. Each
setting used 200 attempts per target. We calculated differences before rounding.

Scoring. We applied both the published numerical criteria and the local rules in Table A1 to the same
AF3 predictions for HyDeNovo-1.0 (200 attempts for each of 168 target conditions). Missing measure-
ments counted as failures.

 • Protein interfaces. The numerical criteria require binder backbone RMSD ≤ 2.5 Å after target back-
   bone alignment, binder pTM ≥ 80 and minimum interface PAE ≤ 1.5 Å. We checked target corre-
   spondence separately (Table A75).
 • Ligand pockets. The 65 single-ligand and 12 multi-ligand tasks speciﬁed ligand identities. In all
   paired comparisons, both HyDeNovo-1.0 and the reference method generated structures with un-
   ﬁxed ligand coordinates. We applied both tests to all 15,400 designs. The strict test assesses atom
   positions and conﬁdence. DISCO requires backbone RMSD and the largest ligand-centre displace-
   ment after protein alignment to be at most 2 Å each (Table A1).
 • Catalytic scaffolds. We required valid motif mapping and sequence, backbone RMSD ≤ 2 Å, motif
   all-atom RMSD ≤ 1.5 Å and minimum interface PAE strictly below 1.5 Å. The main analysis uses
   fully ﬁxed ligands and records clashes separately.
 • Duplex DNA. For both ﬁxed and unﬁxed DNA, we required binder backbone RMSD ≤ 8 Å after
   alignment on all DNA atoms and minimum interface PAE ≤ 1.5 Å.

Table A73: Additional public benchmark conditions. These settings supplement those in Table A6.

Method                            Criterion           Attempts            Passes (%)             Clusters (%)           Coverage
Ligand pockets, ﬁxed coordinates
RFD4-Proteina Low                 Strict                 15,400           2,212 (14.4)             1,057 (6.9)               68/77
RFD4-Proteina Medium              Strict                 15,400           2,161 (14.0)             1,131 (7.3)               70/77
RFD4-Proteina Search              Strict                 15,400           3,519 (22.9)            1,860 (12.1)               72/77
RFD4-Proteina Low                 DISCO                  15,400           6,766 (43.9)            2,630 (17.1)               77/77
RFD4-Proteina Medium              DISCO                  15,400           6,489 (42.1)            2,739 (17.8)               77/77
RFD4-Proteina Search              DISCO                  15,400           8,122 (52.7)            3,604 (23.4)               77/77
Catalytic scaffolds, partially ﬁxed ligand coordinates
RFD4-Proteina Low                 M-CSA                   7,400             981 (13.3)              753 (10.2)               36/37
RFD4-Proteina Medium              M-CSA                   7,400           1,012 (13.7)              823 (11.1)               35/37
RFD4-Proteina High                M-CSA                   7,400           1,126 (15.2)              914 (12.4)               36/37
RFD4-Proteina Search              M-CSA                   7,400           1,448 (19.6)            1,260 (17.0)               37/37
Duplex DNA, ﬁxed context
RFD4-Proteina Low                 DNA                       600                 8 (1.3)                 8 (1.3)                  3/3
RFD4-Proteina Medium              DNA                       600                10 (1.7)               10 (1.7)                   3/3
RFD4-Proteina Search              DNA                       600                27 (4.5)               24 (4.0)                   3/3
Duplex DNA, unﬁxed context
RFdiffusion3                      DNA                       600                 2 (0.3)                 2 (0.3)                  2/3
Each row covers 200 scored attempts per target. Parentheses show the pass rate and distinct passing clusters per 100 attempts.
Coverage counts targets with at least one pass. The two ligand criteria score the same designs. We report these conditions
descriptively and exclude them from the tests in Tables A4 and A5.




                                                                85

## Page 86

HyDeNovo-1.0 Technical Report                                                                                         Hyra Team



O.2 Local comparison at equal sampling depth

Both methods received all-atom structures of the same 24 protein targets. We matched the 12 local
RFD4-Proteina attempts per target to the ﬁrst 12 HyDeNovo-1.0 attempts in generation order, without
ranking. This local run was separate from the published RFD4-Proteina High results. After aligning
target backbones, we measured RMSD over all binder atoms, including side chains (Tables A1 and A7).
For HyDeNovo-1.0, 76/288 designs (26.4%) passed across 19 targets, compared with 48/288 (16.7%)
across 15 targets for RFD4-Proteina. The paired difference was 9.7 percentage points (95% interval, 3.5 to
17.0). Including all 200 HyDeNovo-1.0 attempts per target against the same 12 RFD4-Proteina attempts
gave a difference of 11.9 points (5.7 to 19.0). This second comparison uses unequal sampling depths.

Table A74: Local AF3 pass counts with all-atom protein input. The paired bars show passes in 12 attempts per
target for HyDeNovo-1.0 (blue) and RFD4-Proteina (green). The ﬁnal column includes all 200 HyDeNovo-1.0
attempts per target (Table A9).

Target                 HyDeNovo-1.0 (12)           RFD4-Proteina (12)            Passes out of 12           HyDeNovo-1.0 (200)
01_PD1                                     2                            0                                                       31
04_IFNAR2                                  0                            0                                                        1
05_CD45                                    0                            0                                                       21
12_Claudin1                                1                            2                                                       38
13_BBF14                                   4                            1                                                       77
14_CrSAS6                                  5                            0                                                       91
15_DerF7                                   6                            3                                                      101
18_DerF21                                 10                            2                                                      159
23_BetV1                                   3                            2                                                       41
24_SpCas9                                  5                            4                                                       93
26_CbAgo                                   1                            0                                                       39
28_HER2_AAV                                0                            0                                                        6
29_BHRF1                                   8                            7                                                      161
30_SC2RBD                                  2                            1                                                       39
33_TrkA                                    7                            6                                                       98
35_H1                                      5                            6                                                       82
36_VEGFA                                   3                            0                                                       38
37_IL17A                                   2                            1                                                       41
38_TNFalpha                                1                            0                                                        2
il2ra                                      0                            1                                                        7
il7ra                                      2                            2                                                       40
insulinr                                   6                            7                                                       92
pdl1                                       3                            3                                                       65
tie2                                       0                            0                                                        7
Total                                     76                           48        26.4% vs. 16.7%                             1,370
All columns use the local all-binder-atom criterion (Table A1). At equal depth, HyDeNovo-1.0 had more passes on 14 targets, tied on
six and had fewer on four. The last column includes the ﬁrst 12 HyDeNovo-1.0 attempts. When we changed only the RMSD calculation
to use the binder backbone, 79/288 HyDeNovo-1.0 designs (27.4%) and 49/288 RFD4-Proteina designs (17.0%) passed. This
sensitivity analysis omits the additional public target checks.


Paired bootstrap. We resampled paired target outcomes, keeping all attempts for a given target to-
gether. For Table A74 we report the 2.5th and 97.5th percentiles of 100,000 draws (seed 20261220). We
excluded this exploratory comparison from the Holm correction. For Tables A4, A5, A76 and A79,
we used 10,000 draws per comparison (seed 20261208 for community tasks and motifs, 20261207 for
monomers). We expressed paired rates as integer counts over a common denominator to identify exact
ties. We counted ties in both tails, doubled the smaller add-one tail probability and capped the result at
one.




                                                                86

## Page 87

HyDeNovo-1.0 Technical Report                                                                                                 Hyra Team



O.3 Sensitivity to scoring criteria

The two screens differed in pass counts for protein interfaces, catalytic motifs and ﬁxed DNA. For every
endpoint, they identiﬁed the same targets with at least one pass. The statistical supplement gives joint
frequencies of threshold outcomes for all 33,600 attempts.
Table A75: Numerical criteria and veriﬁcation of protein targets. The upper panel compares the local screen with
published numerical thresholds. The lower panel shows how many designs meeting those thresholds also passed
independent target checks.

Endpoint             Attempts         Local       Numerical only           Local only     Numerical           Rate (%)        95% CI (%)

PPI, backbone             4,800        1,512                       22                0          1,534             32.0        [30.7, 33.3]
PPI, all-atom             4,800        1,370                       32                0          1,402             29.2        [27.9, 30.5]
Ligand, strict           15,400        4,748                       0                 0          4,748             30.8        [30.1, 31.6]
Ligand, DISCO            15,400      11,202                        0                 0         11,202             72.7        [72.0, 73.4]
M-CSA                     7,400        1,108                       4                 0          1,112             15.0        [14.2, 15.9]
DNA, unﬁxed                 600           18                       0                 0              18             3.0          [1.9, 4.7]
DNA, ﬁxed                   600           11                       1                 0              12             2.0          [1.1, 3.5]

Wilson intervals quantify uncertainty in per-attempt pass rates without accounting for variation among targets. Table A4 uses paired
resampling by target. Both ligand rows cover the same 15,400 attempts. Target coverage was unchanged for every endpoint.

Target input        Attempts          Scored         Numerical          Archived         Repeated         Conﬁrmed              Rate (%)
Backbone                 4,800          4,800              1,534             1,512               22               1,534              32.0
All atoms                4,800          4,799              1,402             1,370               32               1,402              29.2
Scored counts complete AF3 scores. Archived and Repeated distinguish passes veriﬁed using the original or repeated AF3 predictions.
The repeats veriﬁed target correspondence. Counts and rates use the original attempts and scores.


Validation of protein targets. We checked residue correspondence, sequence and coordinate con-
straints in all 9,600 generated structures using an independent implementation of the published tests
(RFD4-Proteina Methods, revision 621b785a). We compared only observed atoms and allowed missing
terminal oxygen atoms (OXT) for eight all-atom targets.
One design with an unknown residue counted as a failure before AF3 scoring. Of the 9,599 scored
designs, 2,936 met the numerical criteria. We veriﬁed target correspondence for all of these passes
using 2,882 archived AF3 structures available only after atom mapping and 54 repeat predictions with
the original seeds. We checked the repeat predictions both before and after mapping. For the 6,663
numerical failures, the absence of archived AF3 coordinates limited the checks to generated structures.
No structure examined had a disqualifying substitution at a hotspot or within 5 Å of the binder.
All 54 repeats conﬁrmed the original classiﬁcations. Archived predictions alone give lower bounds of
31.5% for backbone and 28.5% for all-atom inputs, 12.2 and 11.6 percentage points above RFD4-Proteina
High, respectively (both adjusted p = 0.0038).

Cluster yield. We clustered all designs for each target before screening. Changing the scoring rule can
therefore change which clusters contain a passing design. The protocols agreed on every ligand design
within each criterion, allowing paired comparisons of cluster yields. Protein, catalytic and ﬁxed DNA
cluster counts use the local screens. The protocols agreed for all three unﬁxed DNA targets.
Table A76: Ligand cluster yields under the strict and DISCO criteria. Each comparison pairs the same 77 targets
with unﬁxed ligand coordinates.

Comparison                                  HyDeNovo-1.0            Ref.        ∆ (pp)       95% CI (pp)                  p         pHolm

Strict vs. RFD4-Proteina High                           14.4        14.3        +0.06          [-1.0, +1.1]       0.9139          0.9139
DISCO vs. RFD4-Proteina High                            25.6        23.3        +2.31         [+1.0, +3.6]        0.0006          0.0012
Strict vs. RFD4-Proteina Search                         14.4        20.9         -6.55         [-7.8, -5.3]       0.0002          0.0008
DISCO vs. RFD4-Proteina Search                          25.6        29.4         -3.82         [-5.3, -2.4]       0.0002          0.0008

Bold adjusted p values are below 0.05. Yields are distinct passing clusters per 100 attempts. We adjusted these four tests as one
family, separately from the 16 local comparisons in Table A5.




                                                                   87

## Page 88

HyDeNovo-1.0 Technical Report                                                                                          Hyra Team



O.4 Protein and DNA results by target

Both screens yielded at least one pass for each of the same 24 proteins with either input (Table A77).
Restricting RMSD to the binder backbone accounted for all 54 additional passes, 22 with backbone input
and 32 with all-atom input.

Table A77: Protein and duplex DNA pass counts by target. Each column reports passes in 200 attempts. Local
and Benchmark give the counts for HyDeNovo-1.0 under the local rules and the criteria in Table 2. The reference
columns give published counts for RFD4-Proteina High.

Protein target                          Backbone input                                            All-atom input
                                                         RFD4-Proteina                                             RFD4-Proteina
                       Local         Benchmark                                   Local         Benchmark
                                                                 High                                                      High
01_PD1                     26                  26                      28            31                  33                   27
04_IFNAR2                   3                    5                       0            1                   1                    0
05_CD45                    36                  38                        3           21                  21                    0
12_Claudin1                48                  49                      20            38                  38                   28
13_BBF14                   87                  87                      25            77                  77                   13
14_CrSAS6                 119                 123                      29            91                  97                   15
15_DerF7                  115                 118                      58          101                  105                   52
18_DerF21                 167                 169                      69          159                  162                   39
23_BetV1                   47                  47                        7           41                  41                   13
24_SpCas9                 117                 118                      86            93                  94                   64
26_CbAgo                   73                  73                      10            39                  42                    2
28_HER2_AAV                 7                    7                       1            6                   6                    2
29_BHRF1                  173                 173                     142          161                  162                  111
30_SC2RBD                  49                  49                      29            39                  39                   21
33_TrkA                   119                 123                      67            98                 102                   46
35_H1                      54                  55                      42            82                  84                   74
36_VEGFA                   42                  42                      34            38                  39                   25
37_IL17A                   23                  23                      18            41                  42                   18
38_TNFalpha                 1                    1                       0            2                   2                    0
il2ra                       6                    6                     29             7                   8                   30
il7ra                      46                  46                      54            40                  41                   50
insulinr                   76                  77                      98            92                  93                  102
pdl1                       76                  76                      71            65                  66                   71
tie2                        2                    3                       6            7                   7                   10
Total                   1,512               1,534                     926        1,370                1,402                  813
DNA target                               Unﬁxed DNA                                                 Fixed DNA
                                                          RFD4-Proteina                                             RFD4-Proteina
                        Local         Benchmark                                   Local         Benchmark
                                                                  High                                                      High
7m5w                        9                    9                       8            2                   2                    3
7n5u                        5                    5                       8            3                   4                    7
7rte                        4                    4                       5            6                   6                    3
Total                      18                  18                      21            11                  12                   13
For both protein inputs, Benchmark counts designs meeting the published numerical criteria and independent target checks
(Table A75). Totals use 4,800 attempts per protein input or 600 per DNA condition. Table A9 reports local cluster counts.


We tested the same three DNA targets in both conditions. Under the published criterion, one additional
design passed with ﬁxed DNA. The two criteria agreed on every design with unﬁxed DNA.




                                                                88

## Page 89

HyDeNovo-1.0 Technical Report                                                                                             Hyra Team



O.5 Catalytic scaffolds by target

The local M-CSA screen excluded designs with polymer–ligand clashes. Recording clashes separately, as
in the public protocol, raised the pass count by four, from 1,108 to 1,112, with all other criteria unchanged.
Both rates round to 15.0%.
Table A78: Catalytic motif recovery with fully ﬁxed ligands. Each method contributed 200 attempts per target.
The ﬁnal column gives the difference between the HyDeNovo-1.0 pass rate under the published numerical criteria
and the reported RFD4-Proteina High rate.

                                                      RFD4-Proteina                                   RFD4-Proteina
Target               Local        Benchmark                                   Benchmark (%)                                   ∆ (pp)
                                                              High                                         High (%)
M0040_13pk                9                   9                       16                    4.5                     8.0            -3.5
M0050_1dbt                1                   1                       1                     0.5                     0.5            0.00
M0058_1cju                6                   6                       26                    3.0                   13.0         -10.0
M0078_1al6                8                   8                       12                    4.0                     6.0            -2.0
M0092_1dli                1                   1                       1                     0.5                     0.5            0.00
M0093_1dqa                4                   4                       1                     2.0                     0.5            +1.5
M0096_1chm                1                   1                       3                     0.5                     1.5            -1.0
M0097_1ctt               87                  87                       94                   43.5                   47.0             -3.5
M0110_1c0p               30                  30                       26                   15.0                   13.0             +2.0
M0129_1os7             123                 124                     126                     62.0                   63.0             -1.0
M0151_1q0n               13                  13                       32                    6.5                   16.0             -9.5
M0157_1qh5               29                  29                       41                   14.5                   20.5             -6.0
M0179_1q3s               40                  40                       33                   20.0                   16.5             +3.5
M0188_1xel                5                   5                       3                     2.5                     1.5            +1.0
M0209_1lij               36                  36                       34                   18.0                   17.0             +1.0
M0255_1mg5                0                   0                       0                     0.0                     0.0            0.00
M0315_1ey3               24                  24                       12                   12.0                     6.0            +6.0
M0349_1e3v               57                  57                       21                   28.5                   10.5         +18.0
M0365_1pfk                7                   7                       5                     3.5                     2.5            +1.0
M0375_4ts9                1                   1                       0                     0.5                     0.0            +0.5
M0500_1e3i               43                  43                       40                   21.5                   20.0             +1.5
M0552_1fgh                1                   1                       2                     0.5                     1.0            -0.5
M0555_1f8r               30                  30                       53                   15.0                   26.5         -11.5
M0584_1ldm                3                   3                       4                     1.5                     2.0            -0.5
M0630_1j79             126                 127                        92                   63.5                   46.0         +17.5
M0636_1uaq             107                 107                        67                   53.5                   33.5         +20.0
M0663_1rk2               16                  16                       26                    8.0                   13.0             -5.0
M0664_2dhn               33                  33                       17                   16.5                     8.5            +8.0
M0674_1uf7               26                  26                       8                    13.0                     4.0            +9.0
M0710_1ra0               91                  91                       74                   45.5                   37.0             +8.5
M0717_1x7d                9                  10                       16                    5.0                     8.0            -3.0
M0732_1xs1                2                   2                       2                     1.0                     1.0            0.00
M0738_1o98               59                  59                       86                   29.5                   43.0         -13.5
M0739_1knp               25                  25                       34                   12.5                   17.0             -4.5
M0870_1oh9               16                  16                       19                    8.0                     9.5            -1.5
M0904_1qgx                7                   7                       14                    3.5                     7.0            -3.5
M0907_1rbl               32                  33                       46                   16.5                   23.0             -6.5
Total                1,108               1,112                   1,087                     15.0                   14.7             +0.3
Shading identiﬁes targets with changed counts. Rates and differences include attempts that failed preliminary checks or lacked a
required score. Each method contributed 7,400 attempts. The ligand pocket criteria did not change, so Table A10 gives the ligand
counts for both analyses.




                                                                 89

## Page 90

HyDeNovo-1.0 Technical Report                                                                                           Hyra Team



O.6 Contribution of multimodal preference training

We generated 200 designs for each of 168 target conditions with and without multimodal preference
training (MPT), keeping the architecture and decoder ﬁxed. We paired targets within each task and
applied the same numerical thresholds to both groups. The independent checks on protein targets in
Table A75 cover only HyDeNovo-1.0 and do not enter this comparison.

Table A79: Effect of multimodal preference training on pass rates. Panel A shows pass rates as percentages and
paired differences with pointwise intervals in percentage points. Panel B gives pass counts and the published
RFD4-Proteina High results at the same sampling depth.

A   Paired comparisons under the numerical criteria in Table 2

Endpoint               Targets        HyDeNovo-1.0           No MPT          ∆ (pp)       95% CI (pp)               p         pHolm

PPI, backbone               24                   32.0            32.9          -0.9         [-5.0, +3.4]      0.6803         1.0000
PPI, all-atom               24                   29.2            30.7          -1.5         [-6.0, +3.2]      0.5161         1.0000
Ligand, strict              77                   30.8            31.7          -0.9       [-1.9, +0.05]       0.0672         0.2016
Ligand, DISCO               77                   72.7            68.6          +4.1        [+3.1, +5.1]       0.0002         0.0010
M-CSA                       37                   15.0            17.1          -2.1         [-3.1, -1.0]      0.0004         0.0016


B   Pass counts at 200 attempts per target condition

                                                  Published numerical criteria                              Local criteria

                                                                             RFD4-Proteina
Endpoint              Attempts         HyDeNovo-1.0           No MPT                                HyDeNovo-1.0           No MPT
                                                                                        High

PPI, backbone              4,800                 1,534          1,577                     926                 1,512           1,510
PPI, all-atom              4,800                 1,402          1,474                     813                 1,370           1,397
Ligand, strict           15,400                  4,748          4,889                   5,280                 4,748           4,889
Ligand, DISCO            15,400                 11,202         10,565                   9,959                11,202          10,565
M-CSA                      7,400                 1,112          1,264                   1,087                 1,108           1,262
DNA, unﬁxed                  600                     18              17                    21                     18             16
DNA, ﬁxed                    600                     12              13                    13                     11             13

External reference. HyDeNovo-1.0 and RFD4-Proteina High used 200 attempts per target, with unﬁxed ligand coordinates for pocket
design and ﬁxed ligand coordinates for M-CSA (Table 2). Only the two training conditions enter the paired tests in panel A.
Coverage. Pass rates include all 33,600 attempts per condition. Scores were complete for 33,467 HyDeNovo-1.0 attempts and 33,416
No MPT attempts. We counted unknown residues (79 and 151, respectively), failed sequence checks (4 and 3) and missing motif
RMSDs (50 and 30) as failures.
Paired tests. Bold adjusted p values are below 0.05. No MPT denotes omission of multimodal preference training. Positive differences
favour HyDeNovo-1.0. We resampled targets within each endpoint and applied Holm correction to the ﬁve comparisons in panel A.
DNA comparisons are descriptive given the three targets. Both ligand rows use the same 15,400 attempts per condition. Numerical
thresholds were identical across conditions. Table A75 separately veriﬁes protein targets for HyDeNovo-1.0 only.


Coverage and yield. With either protein input, MPT increased coverage from 23 to 24 targets. The
paired intervals for the change in mean pass rate spanned zero. Coverage on M-CSA remained at 36 of
37 motifs, although the mean pass rate fell by 2.1 percentage points. The DISCO pass rate rose by 4.1
points. Both changes remained signiﬁcant after adjustment for multiple comparisons.

Overlap between ligand criteria. Of 15,400 HyDeNovo-1.0 ligand designs, 11,454 passed at least one
test. Among these, 4,496 passed both, 252 passed only the strict test and 6,706 passed only DISCO.
Table 10 examines the effect of MPT on recent targets, secondary-structure composition and geometric
constraints.

P    Author information

Haowei Lin, Cai Zhou and Xiangxin Zhou. All authors are afﬁliated with Tencent Hunyuan.




                                                                90
