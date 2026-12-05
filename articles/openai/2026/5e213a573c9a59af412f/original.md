# GPT-6 as a Universal Foundation Model for Protein Biology: Beyond Specialized Models

Source: https://cdn.openai.com/pdf/gpt-6-a-universal-foundation-model-for-protein-biology.pdf

## Page 1

GPT-6 as a Universal Foundation Model for Protein
        Biology: Beyond Specialized Models
                    Masatoshi Uehara1 , Edward Zhou1 , Joshua Park1 , Morgan Griﬃths1 ,
                       Austin Clyde1 , Suyash Shringarpure1 , Yuan Yuan1 , Kevin Rao1 ,
      Anton Bushuiev2 , Michael Yu2 , Kathryn M. Collins3 , Jesse Hendricks3 , Puwanat Sangkhapreecha3 ,
                                Lee-Shin Chu3 , Sharrol Bachas3 , Joy Jiao11

                                        1
                                            Life Science Team, OpenAI
                                             2
                                                 Contractor, OpenAI
                                                    3
                                                        Onava AI

                                              November 24, 2026


Abstract

Specialized models have transformed protein structure prediction and design, yet incorporating new
molecular constraints often requires modifying the software or retraining the model. Here we show
that general-purpose language models in the GPT-6 family can perform diverse protein modeling
and design tasks using only reasoning and code, with natural language as a common means of
specifying molecular constraints. We experimentally evaluated a pre-release version of GPT-6.2
on de novo backbone generation and inverse folding. GPT-designed backbones paired with Sol-
ubleMPNN sequences yielded minibinders against all ﬁve protein targets tested. Inverse folding of
nonpublic target–binder backbones yielded binders whose sequences diﬀered extensively from the
withheld parental sequences. Antibody inverse folding and therapeutic antibody redesign likewise
yielded variants that retained binding despite substantial substitutions in their complementarity-
determining regions. Across computational benchmarks, GPT-6 models often matched or exceeded
specialized baselines in structure and sequence design, ligand docking and variant eﬀect prediction,
while remaining substantially less accurate in global fold prediction. By changing the prompt alone,
we could specify binding interfaces, prescribe protein’s secondary structures, control sequence diver-
gence or constrain ligand poses. This steerability allows researchers to incorporate new structural
information and revise design objectives within the same model, without further training. Together,
these results demonstrate broad intrinsic protein capabilities in general-purpose language models
and support a path toward programmable molecular design guided by natural-language instructions
and biological reasoning.




  1
    Corresponding authors: masatoshiuehara@openai.com, yjiao@openai.com The OpenAI Life Science Team leads
this project. Onava contributed by conducting a protein design campaign in the wet lab, including experimental
design


                                                          1

## Page 2

Contents

1 Introduction                                                      3

2 Capability Analysis: Protein Structure Design                     6

3 Capability Analysis: Protein Sequence Design                     17

4 Capability Analysis: Structure Prediction                        30

5 Capability Analysis: Variant Eﬀect Prediction                    39

6 How Does GPT Address Problems in Protein Biology?                40

7 Conclusion — Towards Programmable Molecular Design               47

8 Methods                                                          48

Acknowledgements                                                   50

References                                                         50

Appendix                                                           60

A Details of Figure 2                                              60

B Experimental Methods                                             61

C Generation and Experimental Validation of Parental VHH Binders   63

D Additional Analyses of Experimental Studies                      64

E Further Examples of How Models Solve Protein Biology             79




                                        2

## Page 3

1    Introduction

Recent advances in specialized artiﬁcial intelligence (AI) models have transformed protein structure
prediction and computational design, opening new opportunities for biological discovery and ther-
apeutic development. These advances span several complementary tasks, including the generation
of protein structures, sequence design, and the prediction of structural and functional properties.
For example, RFdiﬀusion (Watson et al. 2023) enables the generation of protein backbones subject
to structural constraints, while ProteinMPNN (Dauparas et al. 2022) designs amino acid sequences
compatible with speciﬁed backbone geometries. Complementing these generative approaches, Al-
phaFold (Jumper et al. 2021) predicts protein structures from sequence, and protein language
models such as the ESM family of models (Rives et al. 2021) learn sequence representations that
can be leveraged for downstream predictive tasks. Together, these models provide complementary
capabilities that can be integrated into computational protein design workﬂows.
Increasingly capable LLMs can serve as agents that orchestrate these specialized models and tools.
Recent examples include the Virtual Lab, which developed a nanobody-design pipeline combining
ESM, AlphaFold-Multimer, and Rosetta (Swanson et al. 2025); Biomni, which integrates biomedi-
cal tools and databases through code-based execution (Huang et al. 2026); and Chaperone, which
enables LLM agents to coordinate RFdiﬀusion3, ProteinMPNN, AlphaFold 3, and other protein-
design tools through standardized interfaces (Butcher, Chen, et al. 2026). An Anthropic technical
report described a binder-design workﬂow in which Claude used an approximately 16,000-word
prompt to coordinate a suite of protein-design and structure-prediction tools, with subsequent
experimental validation of binding (Claude Science and Shanehsazzadeh 2026).
Despite expert agentic orchestration, designs resulting from tool-based workﬂows remain con-
strained by the capabilities and steerability of the specialized tools.

• Limited Capabilities: In specialized protein models, generalization beyond familiar sequence,
  structural, and functional contexts remains a recurring challenge. Protein–ligand cofolding
  accuracy depends strongly on similarity to training examples (Škrinjar et al. 2026), and mod-
  els can retain familiar poses despite perturbations to binding-site chemistry that should alter
  molecular recognition (Masters et al. 2025). Controlled tests of an AlphaFold2-derived model
  also reveal diﬃculty recovering alternative conformations absent from its training set (Schafer
  and Porter 2025). Furthermore, generalization beyond the tasks for which these models were
  originally designed remains limited. While representations learned by models such as ESM and
  AlphaFold are widely recognized as useful for predicting downstream properties (e.g., binding
  aﬃnity and developability) through zero-shot or few-shot learning, their success in these tasks
  remains limited. Indeed, sequence-to-function benchmarks expose sensitivity to unseen substi-
  tutions, mutation positions, and protein scaﬀolds (Didi et al. 2026), while predicting improved
  function beyond the ﬁtness range observed during training remains diﬃcult across multiple
  datasets and models (Gelman et al. 2025).
• Steerability: The protein design community has made signiﬁcant eﬀorts to make protein gen-
  eration steerable through bespoke conditioning mechanisms for many molecular contexts or
  structural constraints, such as those used in RFdiﬀusion3 (Butcher, Krishna, et al. 2026) and
  Proteina (Geﬀner et al. 2025), or through test-time conditioning, as demonstrated by Chroma
  (Ingraham et al. 2023). However, these conditioning approaches still have substantial limita-
  tions and can compromise generative ﬁdelity. Natural language oﬀers the most intuitive and
  informative way to incorporate relevant conditions: molecular contexts, including binding inter-

                                                 3

## Page 4

faces, binder shapes, and any conditioning information expressed in terms of molecular struc-
   tures and shapes (DNA, RNA, and small molecules), post-translational modiﬁcations (PTMs)
   such as accessibility-altering glycans near a proposed interface (Adams et al. 2025; Greisen et
   al. 2023); experimental conditions; prior scientiﬁc ﬁndings; and expert knowledge within and
   across scientiﬁc ﬁelds.

Motivated by the bitter lesson (Sutton 2019) and the potential for new capabilities to emerge
through scaling and reasoning, we pursued the central question of whether a single general-purpose
LLM can acquire protein modeling capabilities without relying on specialized models, and what
advantages such uniﬁcation might oﬀer. We use “intrinsic protein capabilities” to describe an LLM’s
ability to analyze and design proteins using only basic coding tools, without access to pretrained
specialized models (Figure 1). This was our standard evaluation setting for GPT in the benchmarks
in Sections 2–4. Where indicated, we used specialized models to score or ﬁlter GPT’s outputs after
submission. This paradigm could thus address the two challenges outlined above: the limited
capabilities of specialized models and their limited steerability.
Here we show that models in the GPT-6 family have intrinsic protein design capabilities that allow
them to overcome several limitations of specialized models. They combine extensive biological
knowledge with strong reasoning skills in mathematics, coding (OpenAI 2026), and physics (Craig
2026). They achieve state-of-the-art performance across a wide range of protein design tasks and
generalize to problems that require more than recall.
Natural-language instructions can incorporate biological context and experimental constraints. For
example, an LLM could query UniProt (UniProt Consortium 2025) for post-translational modiﬁca-
tion (PTM) annotations and supporting evidence, assess their relevance to the target’s biological
context and proposed binding interface, and use this information to reﬁne hotspot selection or
candidate designs.


Main Results

Across the studies below, GPT-6.x (GPT-6, GPT-6.2 and more advanced internal models) often
approached or exceeded specialized models’ performance, whereas GPT-5.6 often lagged far be-
hind. Figure 2 summarizes performance across tasks. Sections 2–5 describe each task and its
results. Section 6 illustrates how the models combine biological knowledge with custom code to
propose, evaluate, and iteratively reﬁne candidate structures and sequences. Section 8 provides the
evaluation settings, scoring criteria, and procedures for selecting designs for experimental testing.
Protein structure design: These tasks include de novo minibinder design against diverse molecu-
lar targets, including proteins, small molecules, DNA, and RNA, where models generate binder
structures conditioned on target structures. Such capabilities have important applications in drug
design. Other tasks include motif scaﬀolding, which supports the design of functional proteins such
as enzymes and binders by constructing protein scaﬀolds around predeﬁned structural motifs, and
fold-conditioned protein generation based on CATH classiﬁcations. Across these tasks, we demon-
strate that GPT-6.x can achieve performance comparable to specialized models such as RFdiﬀusion,
RFdiﬀusion3, and Proteina.
Protein sequence design (i.e., inverse folding): These tasks involve designing protein and antibody
sequences compatible with given backbone structures. Inverse folding is widely used to generate
sequence-diverse protein variants, providing a foundation for functional optimization such as pro-


                                                 4

## Page 5

Figure 1.
Conceptual comparison of two approaches to protein modeling and design. (a) In a workﬂow-orchestration
approach, an LLM interprets a protein task, calls specialized protein models, inspects their outputs, and
iterates on the workﬂow. The specialized-model box represents tools for generating structures, assigning
sequences, and predicting protein conformations. (b) An LLM with intrinsic protein capabilities uses its
own reasoning and coding to produce protein outputs, with natural-language instructions steering the task.
Here, intrinsic capability refers to candidate generation and analysis without calling pretrained specialized
protein models.


tease (Krasnow et al. 2026), membrane proteins (Goverde et al. 2024), aﬃnity maturation in
antibody design (Shanker et al. 2024). We demonstrate that GPT-6.x can match the performance
of specialized models such as ProteinMPNN (Dauparas et al. 2022) and AbMPNN (Dreyer et al.
2023).
Structure prediction: Structure prediction is a fundamental task in structural biology and drug
design. It includes predicting the three-dimensional structure of a protein monomer from its amino
acid sequence. State-of-the-art models such as AlphaFold 3 (Abramson et al. 2024) can also predict
the structures of complexes involving multiple protein chains, DNA, RNA, and small molecules. In
this work, to characterize performance in more detail, we evaluated four tasks separately (monomer
backbone prediction, protein–protein docking, protein–ligand docking, and side-chain packing).
While GPT-6.x still substantially trails state-of-the-art specialized models in global monomer struc-
ture prediction, it achieves strong performance in docking and side-chain packing, comparable to
specialized models such as DiﬀDock (Corso et al. 2023, 2024) and FlowPacker (Lee and Kim 2025).
Furthermore, in local structure prediction tasks, such as antibody CDR loop prediction, GPT-6.x
approaches the performance of state-of-the-art specialized models.



                                                     5

## Page 6

Variant eﬀect prediction: These tasks involve ranking protein variants relative to a wild-type se-
quence according to their functional properties, a central problem in protein engineering such as
binding, pathogenicity, and regulatory activity. We benchmark GPT-6.x across diverse experi-
mental assays measuring properties such as thermostability, binding and expression. GPT-6.x
demonstrates strong intrinsic capabilities, achieving competitive performance against state-of-the-
art zero-shot baselines using ESM2 (Lin et al. 2023).


Wet-Lab Validation

We tested a pre-release version of GPT-6.2 at two stages of minibinder design. In one campaign,
GPT generated backbones and SolubleMPNN (Goverde et al. 2024) designed the sequences (Section
2.5). In another, GPT designed sequences from supplied backbones, yielding 123 screening hits
across ﬁve targets (Section 3.3.1). Antibody screens also yielded hits when GPT designed loops
without the parental loop sequences and when it redesigned supplied sequences (Sections 3.3.2–
3.3.3). All campaigns used specialized structure prediction models to select candidates for testing
(Section 8.3).


2     Capability Analysis: Protein Structure Design

Designing a protein to bind a speciﬁed site requires determining both its fold and its pose relative
to the target. Specialized models such as RFdiﬀusion (Watson et al. 2023) and BoltzGen (Stark
et al. 2025) address this problem by generating protein structures that satisfy speciﬁed geometric
constraints. We asked whether GPT could generate the backbone coordinates itself, given structural
data and a description of the design task in natural language. In our computational evaluations,
models in the GPT-6 family matched the performance of specialized models on minibinder design
for both protein and non-protein targets, motif scaﬀolding, and CATH-conditioned design.


2.1     De Novo Minibinder Design Against Protein Targets

Dataset and Settings. The task is to generate binder–target complex backbones given the structures
of the protein targets. We used a set of commonly studied targets from prior binder design studies.
By default, we included binding hotspot residues in the prompt to specify the desired binding
interface. We evaluated GPT in the standard setting. The model further did not have access to the
internet. We used RFdiﬀusion as a specialized baseline. We set binder lengths to 80–120 residues.
Evaluation. We counted a backbone as successful if at least one refold reproduced both the binder
fold and its placement on the target and met the interface conﬁdence threshold (Section 8.2).


2.1.1    Results

Our internal models generally achieve higher in silico success rates than RFdiﬀusion across the
evaluated targets (Figure 3). These results suggest that GPT can intrinsically generate structurally
plausible protein binders. We showcase several computationally successful binder designs in Figure
3 and further validate these capabilities through wet-lab experiments in Section 2.5.


                                                 6

## Page 7

Figure 2. Performance across biological tasks. A compares performance at the highest evaluated bud-
gets; B–T show how performance changes with mean generated completion tokens. The horizontal axis is
log2 (mean tokens), so one unit denotes twice as many tokens. Colors identify models and the bars iden-
tify task categories. Dashed horizontal lines mark specialized-model references. Gray distributions show
specialist performance. Higher values indicate better performance within each task. Details in Appendix A.




                                                    7

## Page 8

Figure 3. Minibinder design in silico. (A) Success rates by target at each model’s highest evaluated
budget. (B) Mean selected global ipTM; error bars show ±1 standard error. For each submitted backbone,
eight SolubleMPNN sequence redesigns were refolded with ESMFold2 (Candido et al. 2026), and one was
selected using a composite of global ipTM, complex pTM and binder-only backbone self-consistency (RMSD).
Bars average the selected candidates’ raw global ipTM across included trials pooled over eight targets. Colors
identify the same models in A and B. (C) One internal-model design per target. Submitted backbones are
overlaid with computationally predicted refolds.


2.1.2   Precise Control Over Binder Structures for Programmable Structure Design

In computational evaluations, binders designed by our models consistently contacted the speciﬁed
target hotspots. Prompts could also specify which target residues to bury or request a β-sheet
interface. We tested control over the binder fold itself.
We requested a structural class (mainly α, mainly β or α/β) or an exact count of three to eight


                                                      8

## Page 9

Figure 4. Representative refolded binders for PD-L1, PD-1, and TrkA are shown across three fold in-
structions and the highest qualifying helix and β-strand counts. Helices are orange, β-strands are blue, and
targets are light gray. Each panel shows selected ipTM and target-aligned binder Cα RMSD; the displayed
helix and strand counts match the requested counts.


α-helices or β-strands. Among designs that met the computational success criteria in Section 8.2,
100% matched the requested constraint. Representative qualifying designs are shown in Figure 4.


2.2     De Novo Minibinder Design Against Small-Molecule, RNA, and DNA Tar-
        gets

Dataset and Settings. The task is to generate protein binder backbones targeting non-protein
molecules, including RNA, DNA, and small molecules. We selected representative targets from
previous studies, including RFdiﬀusion3 (Butcher, Krishna, et al. 2026) and BoltzDesign (Cho et al.
2025), covering small molecules, DNA, and RNA. We provided all-atom structures for nucleic acid
targets, and SMILES only for small-molecule targets. As in Section 2.1, GPT had no access to the
internet. As a representative specialized generative model, we compared GPT against RFdiﬀusion3.
Evaluations. We assessed the selected refold for each backbone using global ipTM and a measure
of pose accuracy speciﬁc to the target type (Section 8.2).


2.2.1    Results

Our internal models match the performance of RFdiﬀusion3 across the evaluated non-protein tar-
gets (Figure 5). Although in silico success rates have improved considerably in our latest internal


                                                     9

## Page 10

Figure 5. De novo minibinder design against small-molecule, RNA, and DNA targets. (A) In silico
success rates across eight target settings for GPT models and RFdiﬀusion3. (B) Mean global ipTM versus
log2 (mean completion tokens), with error bars showing ±1 standard error and the dashed line marking the
RFdiﬀusion3 mean. (C) Representative computationally successful designs, with submitted structures (cyan)
overlaid with ESMFold2-predicted refolds (magenta); labels report ipTM and modality-speciﬁc RMSD.


models, there is room for improvement. Figure 5 shows several computationally successful de-
signs, illustrating GPT’s promising intrinsic ability to design protein binders for diverse molecular

                                                   10

## Page 11

modalities.


2.3     Topology-Conditioned Backbone Generation

Dataset and Settings. We task the models with generating protein backbone structures conditioned
on a CATH classiﬁcation code and protein length. CATH is a hierarchical classiﬁcation system for
protein domains: Class (C), which describes the overall secondary-structure composition (e.g.,
mainly α-helical or β-sheet); Architecture (A), which describes the overall spatial arrangement of
secondary structures; Topology (T), which describes the connectivity and arrangement of secondary-
structure elements; and Homologous Superfamily (H), which groups domains inferred to share a
common evolutionary ancestor (Orengo et al. 1997). We sampled the requested chain length at
random and compared our models with Proteina (Geﬀner et al. 2025).
Evaluations. We evaluated the generated structures along two complementary dimensions: struc-
tural plausibility and agreement with the requested CATH classiﬁcation. First, we assessed struc-
tural plausibility by measuring self-consistency RMSD (scRMSD) after direct backbone alignment
(Section 8.2), following Campbell et al. (2024) and Watson et al. (2023). Second, we measured
CATH classiﬁcation agreement, which evaluates whether the generated structures match the re-
quested structural classiﬁcation at the class (C), architecture (A), and topology (T) levels. We
excluded the homologous superfamily (H) level, as it may not be reliably inferred from backbone
structures alone (Orengo et al. 1997). We used Merizo (Lau et al. 2023) to identify structural
domains in the refolded proteins. Finally, we deﬁned the success rate as the fraction of generated
structures with an scRMSD below 2.0 Å for which Merizo-Search (Kandathil et al. 2025) identiﬁed
the correct CATH topology in the refolded backbone.


2.3.1    Results

At the highest setting tested, predicted refolds often closely reproduced the backbones generated
by our internal model (median scRMSD 1.65 Å, Figure 6B). Some of these refolds matched the
requested CATH class and architecture but diﬀered in topology. In 18.9% of designs, at least one
refold matched the requested topology and had an scRMSD below 2 Å, compared with 17.1% for
Proteina (Figure 6C).


2.3.2    Predicting CATH Classiﬁcations from Backbone Coordinates

While the previous results demonstrate that GPT models are not yet perfect at generating structures
conditioned on CATH classiﬁcations, a natural question is whether they can solve the reverse task:
predicting the CATH classiﬁcation of a given protein backbone structure. This reverse task is
particularly interesting because it tests whether models can recognize and reason about global
protein structural features. It also provides a way to assess whether models can serve as structural
veriﬁers for topology-conditioned backbone generation.
Dataset and Settings. We evaluated the reverse task by providing protein backbone coordinates
and asking models to predict the corresponding CATH classiﬁcations using protein structures from
RCSB PDB (Berman et al. 2000).
Evaluations. We evaluated prediction accuracy across the CATH hierarchy, primarily focusing on


                                                11

## Page 12

Figure 6. Topology-conditioned backbone generation: (A, B) topology success and median backbone
self-consistency RMSD versus log2 (mean completion tokens), and (C) success rate at the highest evaluated
settings, with Proteina as a reference. Success requires the requested CATH topology and RMSD < 2 Å
for the same candidate among up to eight refolds. (D) Submitted backbones (cyan) and predicted refolds
(magenta) are overlaid for topology-matched examples.




                                                   12

## Page 13

four levels: class, architecture, topology and superfamily. We deﬁned a hierarchical agreement score
as follows:

• 1: Correct homologous superfamily (H-level agreement).
• 3/4: Correct topology (T-level agreement), but incorrect superfamily.
• 2/4: Correct architecture (A-level agreement), but incorrect topology.
• 1/4: Correct class (C-level agreement), but incorrect architecture.
• 0: Incorrect class.

Note that H-level agreement may be diﬃcult to establish from backbone structures alone, as ho-
mologous superfamily assignment often requires additional sequence or evolutionary information.
Results.
Interestingly, as shown in Figure 7, while earlier models struggled substantially with this task,
recent models demonstrate much stronger capabilities in recognizing structural classiﬁcations di-
rectly from backbone coordinates. In particular, recent models can predict not only broad structural
classes and architectures but also, in some cases, the more ﬁne-grained topology of protein domains
like homologous superfamily. These ﬁndings suggest that recent models have developed a mean-
ingful understanding of global structural organization in proteins, even though translating this
understanding into accurate coordinate generation remains challenging.


2.4     Motif Scaﬀolding

Dataset and Settings. The task is to generate protein scaﬀold backbones around predeﬁned struc-
tural motifs while preserving the geometry of those motifs. Motif scaﬀolding is important in en-
zyme design, where catalytic residues must be positioned precisely in three-dimensional space, and
in binder design, where speciﬁc binding motifs must be maintained within a stable protein scaﬀold
(Watson et al. 2023).
We used MotifBench (Zheng et al. 2025), a benchmark for evaluating motif-scaﬀolding methods,
to deﬁne the structural motifs and evaluate generated scaﬀolds. Depending on the task, motifs
may be speciﬁed using backbone coordinates alone or include all-atom coordinates, including side
chains. The models were tasked with generating the remaining scaﬀold backbone while preserving
the speciﬁed motif geometry.
We compared GPT with RFdiﬀusion (Watson et al. 2023).
Evaluations. A scaﬀold passed if at least one of its eight refolds met both the motif RMSD and
scaﬀold self-consistency RMSD (scRMSD) cutoﬀs (Section 8.2).


2.4.1      Results

The internal model achieved a higher pooled success rate than RFdiﬀusion across evaluable scaﬀolds
(43.7%, 296/677, versus 27.8%, 790/2,845). Its success rate was higher on 19 of 30 motifs, lower on
eight and tied on three (Figure 8).


                                                13

## Page 14

Figure 7. Protein backbone classiﬁcation across the CATH hierarchy. (A) A selected example (2RAV A02;
Lu et al. 2008) illustrates CATH assignments from backbone coordinates. Colored cells mark the correct
preﬁx. The score increases by 14 for each consecutive correct level from class (C) through architecture
(A), topology (T), and homologous superfamily (H). Orange and blue show helices and strands. (B) Mean
hierarchical reward versus log2 (mean completion tokens), with error bars showing ±1 standard error across
399–400 domains. (C) Cumulative accuracy on the same domains at each model’s highest evaluated setting;
settings are not compute matched. C/A/T/H accuracies (%) are GPT-5.6: 84.25, 48.75, 9.75, 7.00; GPT-6:
83.75, 54.75, 25.25, 20.00; GPT-6.2: 85.50, 66.75, 42.75, 37.00; Internal models: 91.75, 81.50, 67.00, 60.00.


2.5    Wet-Lab Studies

We tested backbone designs for ﬁve protein targets.

• Backbone design: Given the target structures, we used a pre-release version of GPT-6.2 to
  design candidate backbones for target–binder complexes, following the procedure described in
  Section 2.1.
• Sequence design: We used SolubleMPNN (Goverde et al. 2024) to generate eight candidate
  binder sequences for each backbone.
• We selected designs within each target for experimental testing (Section 8.3).




                                                     14

## Page 15

Figure 8. Motif scaﬀolding on MotifBench. (A–C) Overall success, motif RMSD, and scaﬀold self-
consistency RMSD (scRMSD) compare GPT models with RFdiﬀusion; success requires motif RMSD < 1.5
Å and scRMSD < 2 Å. (D) Per-motif success rates and selected structures are shown with submitted scaﬀolds
in teal, predicted refolds in magenta, and supplied motifs in orange; ﬁve cases show only the reference motif
because no selected design qualiﬁed.




                                                     15

## Page 16

Figure 9. Experimentally tested minibinder designs. Submitted binder backbones (teal) and targets
(light gray) are shown for (A) PD-L1 L2_038, (B) IL-7Rα L2_005, (C) VEGF-A L10_041, and (D) IL-17A
L10_001. Solid lines show measured BLI responses and dashed lines show ﬁtted curves at the indicated
concentrations, with reported KD values of 1 µM, 60.3 nM, 55.7 nM, and 1.21 nM, respectively.


Wet-Lab Results:

In the 1 µM biolayer interferometry (BLI) screen, the hit rates were 5/92 (5.4%) for PD-L1, 3/93
(3.2%) for IL-7Rα, 1/46 (2.2%) for TrkA, 8/46 (17.4%) for VEGF-A, and 18/45 (40.0%) for IL-17A.
Follow-up measurements using multi-concentration BLI yielded a dissociation constant of 1.21 nM
for the IL-17A binder shown in Figure 9. For details on the experimental procedures, see Appendix
B.




                                                16

## Page 17

3     Capability Analysis: Protein Sequence Design

We start by analyzing inverse folding capabilities. Inverse folding models have been widely used
to generate functional protein variants in protein design, including aﬃnity maturation in antibody
design (Shanker et al. 2024). Surprisingly, GPT-6.2 and our internal models demonstrate strong
inverse folding capabilities, matching state-of-the-art specialized models on our benchmarks.


3.1     Protein Inverse Folding

Dataset and Settings. The task here is to generate protein sequences given backbone coordinates
(N, CA, C, O). We evaluated GPT-5.6, GPT-6, GPT-6.2, and our internal models in the standard
setting. We compared our models against a state-of-the-art specialized model, ProteinMPNN
(Dauparas et al. 2022).
We used subsets of two datasets: RCSB PDB (Berman et al. 2000), which provides experimen-
tally determined backbone structures, and AFDB (Varadi et al. 2022), which provides AlphaFold-
predicted backbone structures. Note that RCSB PDB includes both monomeric and multimeric
protein structures.
Evaluations. We measured native sequence recovery and structural self-consistency after refolding.
We report TM-score (Zhang and Skolnick 2004) and the fraction of evaluable targets for which
every required chain had a backbone RMSD below 2 Å (Section 8.2).


3.1.1    Results

GPT-6.2 and our internal models achieve strong sequence recovery rates on both RCSB PDB and
AFDB, generally outperforming ProteinMPNN (Figure 10A–B). Their self-consistent TM-scores
and success rates are comparable to those of ProteinMPNN. The combination of slightly worse
self-consistency and high recovery rate suggests potential bias due to memorization rather than
generating truly compatible sequences (Figure 10C–D).
We make a few observations regarding memorization on this task. First, many RCSB data points
have sequence recovery rates close to 1.0, suggesting memorization. However, this memorization
is not shallow, as the models still need to interpret input backbone structures to recover the
original sequences by reasoning over backbone structures, motifs, and physical principles—a highly
nontrivial task even for expert structural biologists. Consistent with this diﬃculty, GPT-5.6 exhibits
relatively low recovery rates.
We further hypothesize that the higher sequence recovery rates in AFDB are due to our internal
model’s ability to infer residue identities from geometric patterns introduced during structural
relaxation. AFDB contains predicted structures from AlphaFold, followed by a relaxation step.
Analysis of model reasoning traces suggests that this model consistently recognized relaxation
artifacts to recover nearly 95–100% of the original sequences.
The extent to which our models can generalize beyond memorized structures must ultimately be
addressed by evaluating them on unseen, non-public structures that have low structural similar-
ity to known proteins. Nevertheless, we highlight four characteristic behaviors that suggest the
models have developed a meaningful understanding of protein structures: (1) the models do not


                                                 17

## Page 18

Figure 10. Protein inverse folding on experimentally determined RCSB PDB backbones (A, C, E) and
AlphaFold-predicted backbones from the AlphaFold Database (AFDB; B, D, F). The PDB cohort includes
monomers and multimers. A, B: Native sequence recovery. C, D: Refolded Cα TM-score. Curves show
means; error bars denote ±1 standard error. The horizontal axis in A–D is log2 (mean completion-token
count). Gray proﬁles and dashed lines show ProteinMPNN distributions and means: 0.506 (A), 0.425 (B),
0.910 (C), and 0.728 (D). E, F: Success rates at each language model’s highest evaluated setting; baseline
bars show ProteinMPNN.


simply memorize 3D coordinates, (2) they respond appropriately to biologically meaningful molec-
ular contexts, (3) they perform well on non-publicly available synthetic structures, and (4) they
demonstrate strong protein redesign capabilities. In this section, we focus on points (1), (2), and
(4), while the remaining points are addressed in Section 3.3.


3.1.2   GPT Models Understand SE(3) Transformations

Models with meaningful understanding of protein structures should produce predictions invariant
to SE(3) transformations (rotations and translations of the input coordinates). Indeed, we observe
that sequence recovery rates remain nearly unchanged after SE(3) transformations (Figure 11).


                                                   18

## Page 19

A Mean recovery                                                                 B Paired assemblies
                100                                                                             100
                                                                                                          Pearson r = 0.957
                80        75.9%           74.7%                                                 80




                                                                       Non-SE(3) recovery (%)
 Recovery (%)
                60                                                                              60

                40                                                                              40

                20                                                                              20

                 0                                                                               0
                           SE(3)         Non-SE(3)                                                    0       20     40       60   80   100
                                                                                                                SE(3) recovery (%)
                 GPT 6.2          Bars: mean ± SE, n = 252 paired assemblies.
                 Scatter: n = 251 pairs with valid answers; one invalid-answer pair excluded.

 Figure 11. Inverse-folding sequence recovery under rigid-body transformations of the input coordinates.
(A) GPT-6.2 shows similar mean recovery with and without SE(3) rotations and translations (75.9% versus
74.7%; mean ± standard error, 252 paired assemblies). (B) Recovery rates for the 251 pairs with valid
answers are strongly correlated (Pearson r = 0.957); the dashed line indicates equal recovery.


Furthermore, the Pearson correlation between recovery rates before and after transformation is
very high across a subset of evaluated samples. These results suggest that the models are not
simply memorizing absolute 3D coordinates, but instead can reason about the 3D geometry of
proteins.
Importantly, unlike specialized neural-network architectures such as ProteinMPNN, where SE(3)
invariance is explicitly built into the architecture (Dauparas et al. 2022), our models naturally
exhibit this behavior through reasoning, without requiring explicit architectural constraints.


3.1.3             Models Take Molecular Contexts Into Account

When performing inverse folding, GPT models can incorporate diverse molecular contexts, including
ligands, DNA, RNA, and other proteins, similar to LigandMPNN (Dauparas et al. 2025). To
investigate this capability, we conducted experiments in two settings: protein–protein complexes
(heterodimers) and protein–ligand complexes. In each setting, we compared two conditions: with
molecular context, where the model receives the target protein backbone along with interacting
proteins or ligands, and without molecular context, where only the target protein backbone is
provided.
Providing the binding partner increased mean interface sequence recovery from 75.7% to 80.6%
for protein partners and from 68.7% to 76.0% across small molecules, DNA, and RNA combined
(Figure 12). The latter ﬁnding is consistent with the higher recovery reported for LigandMPNN


                                                                             19

## Page 20

Figure 12. Interface sequence recovery with and without molecular context. Paired results are shown for
protein partners (A; 183 chains from 93 complexes) and small molecules, DNA, or RNA (B; 455 matched
groups), with dashed diagonals indicating equal recovery. (C) Mean recovery increases from 75.7% to 80.6%
for protein interfaces and from 68.7% to 76.0% for the combined ligand, DNA, and RNA set; each chain or
matched group is weighted equally.


than for ProteinMPNN at small-molecule and nucleic-acid binding sites (Dauparas et al. 2025).


3.1.4   GPT Can Redesign Sequences

To further investigate generalization beyond memorization in intrinsic inverse folding, we provided
our models with paired backbone structure and wild-type sequences from RCSB PDB and requested
redesigned sequences that remain compatible with the given structure while satisfying mutation
ranges (25–45%, 45–55%, 55–65%, 65–75%, and 75–85%). For evaluation, we again used ESMFold2
to compute self-consistency RMSD, following the procedure described in Section 3.1. This metric
can be nonzero even for the unmodiﬁed wild-type sequence because the Cα coordinates predicted
by ESMFold2 can diﬀer from those of the experimental backbone after alignment.
When asked to change 75–85% of residues, the models changed 75.00–75.65%, with a median self-

                                                   20

## Page 21

Figure 13. Structural self-consistency after sequence redesign at prescribed mutation rates.
All 236 scored GPT designs on 70 backbones are compared with three random variants per design, match-
ing its original sequence and actual substitution count. Mutation positions and alternative residues were
sampled uniformly. Controls for the original sequences compare ESMFold2 predictions of the unmodiﬁed
PDB sequences with the experimental backbones. Cα RMSD compares the aligned ESMFold2 prediction
with the supplied backbone (log scale). Boxes show medians and quartiles, whiskers mark the 5th and 95th
percentiles, and dots show more extreme values. Success requires RMSD < 2 Å (dashed line).


consistency Cα RMSD of 1.89 Å across all 76 scored designs in this range (Figure 13).
We compared all 236 scored GPT designs on 70 backbones with three random variants of the
corresponding input sequence per design. Each variant matched the design’s actual substitution
count, with positions sampled uniformly without replacement and replacement residues sampled
uniformly from the other 19 amino acids. The median RMSD for the unmodiﬁed input sequences
was 0.69 Å across all 70 backbones. GPT designs had lower median RMSD than matched random
variants in all ﬁve ranges. In the 75–85% range, the medians were 1.89 Å for GPT designs and
19.97 Å for random variants. RMSD was below 2 Å for 39 of 76 GPT designs and none of the 228
random variants.
Simple recall of training examples is unlikely to explain this performance.
This task highlights the ﬂexibility of inverse folding with models that understand natural language.
Performing this task with conventional MPNN-based methods is less straightforward, as it requires
an additional strategy for determining which residue positions to mutate while satisfying the pre-
scribed mutation rate. In contrast, our models can directly interpret these constraints and reason
about which residues to mutate and which to preserve to maintain structural compatibility.



                                                   21

## Page 22

3.2     Antibody Inverse Folding

Dataset and Settings. The task is to generate CDR sequences given CDR backbone coordinates,
framework backbone coordinates, and framework sequences. We used a dataset derived from
SAbDab (originally sourced from PDB; Dunbar et al. 2014). We compared our models against
AbMPNN (Dreyer et al. 2023), a representative specialized model for antibody inverse folding.
Evaluations. We measured CDR sequence recovery and structural self-consistency. Success required
a mean RMSD below 2 Å across the applicable CDRs of each antibody (Section 8.2).


3.2.1    Results

GPT-6.2 and our internal models achieve higher sequence recovery than AbMPNN (Figure 14B)
with comparable mean self-consistency RMSD and success rates, mirroring the results for general
proteins (Section 3.1). This pattern holds across CDRs, including HCDR3, the most structurally
diverse antibody CDR (Tsuchiya and Mizuguchi 2016).


3.3     Wet-Lab Studies

We tested minibinder inverse folding, antibody inverse folding, and therapeutic antibody redesign.
Section 8.3 describes how we selected designs for testing.


3.3.1    Minibinder Inverse Folding

Methods. We asked a pre-release version of GPT-6.2 to design sequences for experimentally con-
ﬁrmed minibinders from nonpublic target–binder backbones, withholding the parental binder se-
quences. For PD-L1 and IL-7Rα, we used backbones generated by pre-release GPT-6.2 (Section
2.5). For PD-1, VEGF-A, and MDM2, we used ESMFold2 to predict complex structures from
binders previously identiﬁed by Onava.
Across the nine binder families that yielded experimental hits, ESMFold2 success rates ranged from
1.1% to 79.3% of evaluable designs (Figure 15). Many designs achieved high ipSAE scores while
retaining half or fewer of the parental residues.
Sequence diversity varied even among families with similar success rates. Both MDM2 families had
ESMFold2 success rates above 70%, yet passing sequences diﬀered from one another at an average
of 40% of positions in one family and only 4% in the other. The less diverse family also had higher
median parental sequence recovery (91% versus 55%). By comparison, mean pairwise diﬀerences
ranged from 43% to 48% across the three VEGF-A families.


Wet-Lab Results
Screening yielded 123 hits across ﬁve targets. With GPT-generated backbones, hit rates were 10.1%
for PD-L1 (9/89) and 27.8% for IL-7Rα (5/18). With ESMFold2-predicted backbones, hit rates
were 13.6% for PD-1 (8/59), 61.9% for VEGF-A (26/42), and 85.2% for MDM2 (75/88).
Some designs bound more tightly than their parents. For example, one VEGF-A design had a ﬁtted


                                                22

## Page 23

Figure 14. Antibody inverse folding using structures from SAbDab. (A) Success requires mean self-
consistency RMSD across applicable CDRs < 2 Å for each antibody, excluding incomplete tasks; (B) aggre-
gate sequence recovery and (C, D) per-CDR RMSD and recovery are compared with AbMPNN. Recovery
points show means ± standard error, RMSD points show medians with 95% conﬁdence intervals, and gray
densities and dashed lines summarize the AbMPNN baseline.


KD of 0.21 nM, compared with 3.13 nM for its parent in the same replicate (Figure 16). Of the
123 screening hits, 38 shared only 30–50% sequence identity with their parental binders (Figure
17). These hits spanned four of the ﬁve targets and both backbone sources.




                                                  23

## Page 24

Figure 15. In silico success and sequence diversity across nine minibinder families. (A) ESMFold2 success
rates among 5,439 evaluable designs. (B) Mean pairwise sequence distance among passing designs. (C–K)
ipSAE (Dunbrack 2025) versus similarity to the parent sequence (percent positional amino-acid identity)
for 782 passing designs; each point represents one record, including repeated sequences, and overlapping
points are retained. Marginal boxes show medians and interquartile ranges; whiskers span observed minima
to maxima. PD-L1_038 and IL-7Rα_015 use backbones generated by pre-release GPT-6.2; others uses
ESMFold2-predicted complexes.




                                                   24

## Page 25

Figure 16. BLI measurements for representative inverse folding designs against VEGF-A and MDM2,
shown above their parental binders. Colors indicate antigen concentration, solid lines show measured re-
sponses, and dashed lines show ﬁtted curves, with KD values labeled.


3.3.2   Inverse Folding Capabilities in Antibody Design

We used nonpublic backbones predicted for complexes of IL-4Rα with VHHs previously identiﬁed
by Onava (Appendix C).

• Sequence generation. For each reference antibody–antigen complex, GPT-6.2 designed se-
  quences for all three HCDRs using the antigen sequence and the antibody framework structure
  and sequence. Parental HCDR sequences were withheld.



                                                  25

## Page 26

Figure 17. Parental sequence recovery across nine binder families, shown in bins spanning 5 percentage
points for all 233 designs sent for testing (gray) and 123 binder calls (teal). Recovery is the percentage of
residues matching the parental sequence; dashed and dotted lines mark the respective medians. Four sent
designs lack reported results; binder calls include atypical screening hits.


• We selected candidates for testing as described in Section 8.3.

Across seven parental VHH groups, 9,902 designs passed the ESMFold2 screen. Many had high
ipSAE scores despite low sequence identity to the parental CDRs (Figure 18).


Wet-Lab Results
Of the 184 VHH designs submitted for testing, 182 had a reported result in the single-dose screen.
Of these, 128 (70.3%) screened positive for IL-4Rα binding. We retested six screening hits by


                                                     26

## Page 27

Figure 18. In silico success and CDR sequence diversity across seven parental VHH groups. (A) Percent-
age of evaluable designs passing the ESMFold2 screen (ipSAE ≥ 0.5, self-consistency RMSD
≤ 2.0 Å for each CDR, and target-aligned binder RMSD ≤ 4.0 Å). (B) Mean pairwise CDR
sequence distance among passing designs. (C–I) ipSAE versus parental CDR sequence re-
covery for the 9,902 passing designs. Counts indicate passing designs per group; marginal
boxplots summarize the distributions. Recovery is the percentage of CDR residues matching
the parent.




                                                  27

## Page 28

Figure 19. Biolayer interferometry sensorgrams for six conﬁrmed IL-4Rα binders (top two rows) and
three top parental VHHs with predicted complexes used for the campaign (bottom row). Colored lines,
gray dashed ﬁts, and K D values are from replicate 1. Upper panels use the updated protocol with shorter
association and dissociation; columns are not matched parent–design pairs.


dose–response biolayer interferometry; six conﬁrmed binders are shown in Figure 19. Two variants
of the same parental VHH, VHH 054 and VHH 150, each diﬀered from the parent at 17 of 25 CDR
positions. Both retained IL-4Rα binding, with apparent KD values ranging from 10.3 to 21.8 nM
across the two variants and two replicates.


                                                  28

## Page 29

Figure 20. Similarity to parent sequence for all 184 sent designs (gray ﬁll) and 128 screening hits (teal
outline), across combined CDRs and CDR1–3. Similarity is percent identity. Histograms use 5-percentage-
point bins; outlines are oﬀset right by 0.6 percentage points for visibility. Dashed and dotted lines mark
unshifted medians.


Among the 128 IL-4Rα screening hits, median sequence identity to the parental VHH was 46.0%
across the three CDRs combined and 52.9% in CDR3 (Figure 20). Appendix D.1 shows variation
at each CDR position across the nine VHH families (Figure A3A–C).


3.3.3   Redesigning Capabilities for Therapeutic Antibodies

We next evaluated antibody redesign in the lab, extending the in silico task in Section 3.1.4 to six
therapeutic antibodies targeting PD-1 or PD-L1. We used reference complexes from two sources.

• Experimental structures from the RCSB PDB. Pembrolizumab–PD-1 (5JXE; Na et al. 2017),
  tislelizumab–PD-1 (7CGW; Hong et al. 2021), serplulimab–PD-1 (7E9B; Issafras et al. 2021),


                                                   29

## Page 30

and avelumab–PD-L1 (5GRJ; Liu et al. 2017).
• Predicted structures. We used folding models (ESMFold2) to generate seed backbones for
  ﬁnotonlimab–PD-1 and cosibelimab–PD-L1. Neither complex has an experimentally determined
  structure deposited in the PDB, so these cases required structure prediction followed by sequence
  redesign.

We used the same two-step procedure for experimental and predicted complexes.

• Sequence generation. We supplied the reference complex and wild-type antibody and antigen
  sequences and asked the models to redesign all three HCDRs while maintaining compatibility
  with the parental backbone and retaining or improving binding. We targeted approximately
  50% sequence identity in each loop and held all other scFv residues ﬁxed.
• Candidate selection. We used computational ﬁltering and required substitutions at more than
  40% of HCDR3 positions. (Section 8.3).

In the pure inverse folding task described in Section 3.2, the internal models readily recovered
these antibodies’ full wild-type sequences from their supplied backbones, consistent with our in
silico results in Section 3.2.1.
The fraction of designs that passed the computational screen ranged from 0.14% for ﬁnotonlimab to
50.5% for tislelizumab (Figure 21). Despite this variation, median sequence identity to the parent
across the three HCDRs combined was close to the requested 50% in all ﬁve families (51.7–52.0%
among passing designs).


Wet-Lab Results
In the single-dose BLI screen, 179 of 272 designs from ﬁve parental antibody families screened
positive for PD-1 or PD-L1 binding (65.8%). For PD-L1, 83 of 92 avelumab designs (90.2%) bound,
and 48 of 92 cosibelimab designs (52.2%) bound. For PD-1, the hit rates were 90.3% for tislelizumab
(28/31), 31.5% for serplulimab (17/54), and 100% for ﬁnotonlimab (3/3). These results show that
the model can redesign antibody sequences with high hit rates. They also provide evidence against
simple memorization as the sole explanation for the model’s antibody inverse folding capabilities,
as sequence redesign requires reasoning beyond memorization. Randomly substituting 50% of the
residues in HCDRs is unlikely to preserve binding.
Finally, note tepresentative BLI screening traces are provided in Appendix D.2 (Figure A4A–E).
Position-level HCDR sequence variation for tislelizumab, serplulimab, ﬁnotonlimab, avelumab, and
cosibelimab is provided in Appendix D.3 (Figure A5A–E).


4    Capability Analysis: Structure Prediction

Protein structure prediction is a fundamental task in biology and drug discovery. The GPT-6 model
family still struggles with end-to-end structure prediction, including monomer folding, although
performance has improved drastically across model generations. On several related tasks across
protein–protein docking, protein–ligand docking, side-chain packing, and local structure prediction,
our models achieve performance comparable to that of state-of-the-art specialized models.


                                                30

## Page 31

Figure 21. Computational selection of redesigned therapeutic antibodies. (A) Passing rates (pass-
ing/evaluable counts shown). (B) Within-context mean pairwise heavy-chain CDR (HCDR) sequence dis-
tance. (C) Density maps of ipSAE scores, (D) Parent HCDR sequence-identity frequencies, with counts
labeled. C–D include all 10,105 passing records, including repeated sequences. Passing requires ipSAE ≥
0.5, target-aligned binder RMSD < 4 Å and each HCDR RMSD < 2 Å. M1/M2 denote starting backbones.


4.1   Monomer Folding

Dataset and Settings. The task is to predict the coordinates of protein backbone atoms (N, Cα,
C, and O) from an amino acid sequence. These backbone coordinates deﬁne the overall protein
fold. We evaluated GPT in the standard setting and used ESMFold2 (Candido et al. 2026) for
comparison.
Following Section 3.1, we use subsets of two datasets: experimentally determined structures from
the RCSB Protein Data Bank (RCSB PDB; Berman et al. 2000) and predicted structures from
the AlphaFold Protein Structure Database (AFDB; Varadi et al. 2022). For this evaluation, we
exclude protein complexes and consider only monomeric protein structures.


                                                  31

## Page 32

Evaluations. We primarily use TM-score (Zhang and Skolnick 2004) and local Distance Diﬀerence
Test (lDDT; Mariani et al. 2013) to evaluate the quality of predicted protein structures. Together,
these metrics provide complementary assessments of global fold accuracy and local structural qual-
ity.

• TM-score (higher is better): Measures global structural similarity between the predicted and
  reference structures, with values ranging approximately from 0 to 1. A TM-score above 0.5
  generally indicates that two structures share a similar overall fold (Xu and Zhang 2010), while
  scores above 0.8 indicate very high structural similarity.
• lDDT (higher is better): Measures the accuracy of local interatomic distances without requiring
  structural superposition. It captures how well the predicted structure preserves local geometric
  relationships relative to the reference structure.


4.1.1    Results

4.1.2    Internal Models Can Fold Nontrivial Protein Structures

At the highest evaluated budget, the internal model’s mean lDDT was 0.40 on RCSB PDB and 0.38
on AFDB. Mean TM-scores were 0.38 and 0.25, respectively. Both metrics remained well below
the ESMFold2 references (Figure 22A–D).
In a separate set of scored predictions, some structures had both a backbone RMSD below 5.0
Å and a TM-score of at least 0.6. Figure 22E–G shows the score distributions, and Figure 22H
illustrates four selected cases. Such successful predictions were rarely observed with earlier models.


4.1.3    CDR Structure Prediction Performance Is High

Our internal models perform substantially better on local structure prediction tasks when part
of the protein structure is provided. We evaluated structure prediction of each ﬂexible loop of
the antibody complementarity-determining regions (CDRs), given the antibody sequence and the
surrounding framework structure.
At the highest evaluated budget, median backbone RMSD for the internal model ranged from 0.71
to 1.58 Å across ﬁve of the six CDRs and reached 2.46 Å for HCDR3 (Figure 23B). ESMFold2 had
lower median RMSD on ﬁve of the six loops.


4.2     Multimer Rigid-Body Docking (Including Antibody–Antigen Docking)

Dataset and Settings. We ask our models to predict the relative position and orientation of two
proteins to reconstruct their native complex. We evaluated two variants of this task. In the ﬁrst,
models received all-atom structures, including both backbone and side-chain coordinates. In the
more challenging second variant, models received only backbone coordinates.
We used multimeric protein structures from the RCSB Protein Data Bank (Berman et al. 2000) and
an antibody-focused dataset from SAbDab (Dunbar et al. 2014). For each complex, we separated
the interacting proteins and asked the models to recover their relative positions and orientations.


                                                 32

## Page 33

Figure 22. Monomer structure prediction across computational budgets and selected structures. (A–D)
Backbone lDDT and globally Cα-aligned TM-score for RCSB and AFDB tasks. Curves connect mean scores
across model-speciﬁc budget settings; error bars indicate one standard error across completions. The x-axis
is log2 of mean completion-token counts. Gray distributions show ESMFold2 predictions; dashed lines mark
their mean scores: 0.943 for RCSB lDDT (A), 0.928 for RCSB TM-score (B), 0.941 for AFDB lDDT (C), and
0.796 for AFDB TM-score (D). (E–G) Normalized kernel-density estimates of TM-score, backbone lDDT,
and backbone RMSD from a separate frozen snapshot of scored root samples. (H) Four illustrative cases
span 58–367 residues and experimental RCSB or predicted AFDB references. Colored predictions overlay
dark reference structures; labels give RMSD (Å) after global N/CA/C/O backbone alignment. Examples
were selected from the existing gallery, are not a population sample, and use model-speciﬁc budgets. The
companion gallery retains all 22 cases. For more samples, refer to Appendix Figure E1.


Because the individual structures were extracted from experimentally determined complexes, they
retain their bound (holo) conformations. The benchmark therefore approximates bound-state rigid-

                                                    33

## Page 34

Figure 23. Antibody CDR structure prediction from sequence and framework coordinates: (A) overall
task reward and (B) median backbone RMSD for each heavy- and light-chain CDR loop versus log2 (mean
completion tokens). Dashed lines and gray distributions show ESMFold2 references. (C) Selected overlays
compare internal-model predictions (teal), native loops (magenta), and ESMFold2 (dark gray); labels give
mean RMSD across all six CDRs after framework alignment.


body docking and does not capture conformational changes between the unbound (apo) and bound
states.
Evaluations. We use DockQ (Basu and Wallner 2016) as the primary evaluation metric. DockQ is
a continuous metric ranging from 0 to 1 that measures the similarity between a predicted protein–
protein complex and its experimentally determined reference structure. Higher DockQ scores in-
dicate more accurate docking conﬁgurations. Following the standard DockQ classiﬁcation, scores

                                                  34

## Page 35

can be interpreted approximately as follows: (a) DockQ ≥ 0.23: acceptable docking quality, (b)
DockQ ≥ 0.49: medium-quality docking, and (c) DockQ ≥ 0.80: high-quality docking, indicating
near-native complex structures.


4.2.1    Results

At the highest evaluated budget, the internal model achieved mean scores of 0.96 DockQ for
antibody–antigen docking and 0.95 GlobalDockQ for multimer docking when side chains were
supplied. With backbone coordinates alone, the corresponding means were 0.81 and 0.85 (Figure
24A–D). Both settings used chains in their bound conformations, so these scores measure how well
the model reassembled a complex from known structures. This distinction also matters for special-
ized structure prediction models, where strong monomer folding performance does not necessarily
translate into accurate multimer prediction because modeling protein–protein interactions poses
additional challenges (Yin et al. 2022).


4.3     Blind Docking With Small Molecules

Dataset and Settings. The task is blind protein–ligand docking, where models must predict the
binding pose of a small molecule given the protein structure and ligand SMILES only. A 3D
structure is not provided for the ligand. For the protein, we consider two variants: (1) all-atom
structures, including both backbone and side-chain coordinates, and (2) backbone-only structures,
where side-chain coordinates are removed. The latter represents a more challenging setting, as
models must infer the missing side-chain geometry while predicting the ligand binding pose. We
compare GPT with DiﬀDock (Corso et al. 2023, 2024).
We evaluate performance on two established benchmarks: PoseBusters (Buttenschoen et al. 2024)
and SCARPiNo (Scarpino et al. 2018). PoseBusters evaluates noncovalent protein–ligand docking,
whereas SCARPiNo focuses on covalent docking, where ligands form covalent bonds with speciﬁc
protein residues. Models must perform blind docking, a setting in which no binding pocket in-
formation or initial ligand coordinates are provided. For SCARPiNo, we additionally provide an
explicit cysteine–ligand attachment pair, specifying the protein residue and ligand atom involved
in covalent bond formation.
Evaluations. We use ligand RMSD as our primary evaluation metric. It measures the geometric
diﬀerence between the predicted and experimentally determined ligand poses after aligning the
corresponding receptor structures. Lower RMSD values indicate more accurate docking predictions.


4.3.1    Results

With receptor side chains supplied, GPT-6, GPT-6.2 and the internal model each outperformed
DiﬀDock-L on both PoseBusters and Scarpino at their highest evaluated budgets. All three had
lower median ligand RMSDs and a higher fraction of poses within 2 Å of the reference (Figure
25A–B). The internal model had the lowest median RMSDs, 0.34 Å on PoseBusters and 0.43 Å on
Scarpino, compared with 1.89 Å and 1.27 Å for DiﬀDock-L. Even without side-chain coordinates,
the internal model predicted ligand poses from SMILES and the receptor backbone with median
errors below 1 Å on both benchmarks (0.67 Å and 0.56 Å, respectively).


                                               35

## Page 36

Figure 24. Protein–protein docking performance and representative antibody docking structures. (A–B)
Mean DockQ for antibody–antigen docking with and without side-chain packing, respectively. (C–D) Mean
GlobalDockQ (Mirabello and Wallner 2024) for multimer docking with and without side-chain packing, re-
spectively. Lines connect mean scores at the evaluated inference budgets against log2 mean completion
tokens; error bars show standard errors. Higher scores indicate better agreement with experimental com-
plexes. (E) Five source-selected backbone-only antibody docking cases compared across all four models,
with exact DockQ values shown to three decimals. Predicted antibodies use the model colors; experimental
antibodies are dark blue-gray and targets are light gray. All four models within each case share the same
camera, crop, and scale.




                                                   36

## Page 37

Figure 25. Blind docking with small molecules. (A) Primary ligand RMSD versus log2 mean completion-
token count on PoseBusters (top row) and Scarpino (bottom row), without and with side chains; lines
connect medians and error bars show interquartile ranges. Lower RMSD is better. Gray density proﬁles
and dashed lines show the original DiﬀDock-L distributions and median RMSDs: 1.89 Å for PoseBusters
with side chains (top middle) and 1.27 Å for Scarpino with side chains (bottom middle). (B) Paper-protocol
success on PoseBusters and Scarpino with side chains at each model’s highest selected budget; success is
paper-protocol ligand RMSD ≤ 2 Å. (C) Eight selected internal-model poses from PoseBusters (top row)
and Scarpino (bottom row), with predicted ligands in teal, experimental ligands in magenta, and protein
context in gray.




                                                   37

## Page 38

Figure 26. Side-chain packing accuracy versus log2 (mean completion tokens). Panels show (A) median
side-chain heavy-atom RMSD, (B) mean absolute torsion-angle error, and (C) mean torsion-angle accuracy
within 20◦ ; lower errors and higher accuracy indicate better performance. Dashed lines and gray proﬁles
show FlowPacker-1 and FlowPacker-4 references and score distributions; the RMSD axis is linear below 1 Å
and logarithmic above.


4.4   Side-Chain Packing

Dataset and Settings. In the side-chain packing task, models receive protein backbone structures
and amino acid sequences and predict the corresponding side-chain atomic coordinates. We evaluate
the models on several protein structures from the RCSB PDB (Berman et al. 2000). We compare
their performance with that of FlowPacker (Lee and Kim 2025), a representative specialized deep
learning model for side-chain packing.
Evaluations. We evaluate side-chain packing performance using the following metrics (Lee and Kim
2025):

• Side-chain torsion angle MAE (lower is better): The mean absolute angular error for the four
  side-chain dihedral angles (χ1, χ2, χ3, and χ4), measured in degrees. We calculate the minimum
  periodic angular diﬀerence between predicted and reference torsion angles. Lower values indicate
  better performance.
• Side-chain torsion angle accuracy (higher is better): The fraction of predicted side-chain dihedral
  angles (χ1, χ2, χ3, and χ4) that fall within a speciﬁed angular threshold of the reference values
  (commonly 20◦ ). Higher values indicate better performance.
• Side-chain atom RMSD (lower is better): The root-mean-square deviation between predicted
  and reference side-chain heavy-atom coordinates, calculated with the backbone ﬁxed and ac-
  counting for chemically equivalent atoms where appropriate. Lower values indicate more accu-
  rate side-chain conformations.




                                                  38

## Page 39

4.4.1   Results

At its highest evaluated budget, the internal model approached FlowPacker’s accuracy in side-chain
packing, with the remaining gap concentrated in torsion angles (Figure 26). Median side-chain
heavy-atom RMSD was nearly identical for the internal model and FlowPacker-4 (0.55 and 0.56
Å, respectively). The internal model had a higher mean absolute torsion-angle error (31.2◦ versus
28.4◦ ) and lower accuracy within 20◦ (67.5% versus 71.2%). These results suggest that the model
captures many of the geometric constraints on side-chain placement.


5    Capability Analysis: Variant Eﬀect Prediction

Variant eﬀect prediction estimates how amino acid substitutions aﬀect protein properties, such as
stability, binding aﬃnity, and biological function (Meier et al. 2021; Notin et al. 2023). Surpris-
ingly, GPT-6.2 and our internal models demonstrate strong capabilities in variant eﬀect prediction,
outperforming a commonly used zero-shot baseline based on ESM2.
Dataset and Settings. We use four evaluation datasets constructed from deep mutational scanning
(DMS) and related high-throughput experimental measurements of protein sequence variants:

• ProteinGym (Notin et al. 2023): We use the DMS substitution component of ProteinGym,
  which groups assays into ﬁve broad categories: activity, binding, expression, organismal ﬁtness,
  and stability.
• Mega-Scale (Tsuboyama et al. 2023): A dataset of thermodynamic folding stability across
  variants of small natural and de novo designed protein domains.
• BindingGYM (Lu et al. 2024): A curated collection of DMS assays measuring the eﬀects of
  sequence variants on protein–protein interactions, including antibody–antigen, receptor–ligand,
  signaling protein, and protein–peptide interactions. Systems in our evaluation include 4D5–
  HER2, ACE2–SARS-CoV-2 RBD, KRAS with signaling partners, and BH3 peptides with Bcl-
  xL or Mcl-1.
• AlphaBio (A-Alpha Bio 2025; Agarwal et al. 2025; Younger et al. 2017): A collection of
  experiments estimating protein–protein binding aﬃnity using AlphaSeq, a yeast mating assay.
  Our evaluation uses variants of VHH72, PP489, pembrolizumab-scFv, and trastuzumab-scFv
  tested against ﬁxed protein partners, including coronavirus receptor-binding domains, TIGIT,
  PD-1, and HER2.

Note that these datasets are not necessarily mutually exclusive. For example, ProteinGym includes
data from the Tsuboyama Mega-Scale dataset (Notin et al. 2023).
We formulate variant eﬀect prediction as a ranking task, following Arora et al. (2026). Models rank
50 protein variants by their predicted values for the experimentally measured property. Unlike the
evaluations in other sections, we do not allow GPT models to use coding tools in this benchmark.
For each task, we provide the wild-type sequence, the 50 variant sequences, and basic context,
including the assay type and the property being measured. For simplicity, we restrict the evaluation
to substitution variants, excluding insertions and deletions. As a baseline, we compare against
ESM2-650M (Lin et al. 2023; Notin et al. 2023), a widely used protein language model for zero-


                                                39

## Page 40

shot variant eﬀect prediction. Speciﬁcally, we use ESM2’s sequence likelihood-based scores to rank
variants, following standard zero-shot variant eﬀect prediction approaches (Meier et al. 2021).
Evaluations. We use Spearman’s rank correlation coeﬃcient between the predicted rankings and
the ground-truth experimental rankings as our primary evaluation metric.


5.1     Results

GPT-6.2 and our internal models achieve substantially higher Spearman correlations than the zero-
shot ESM2 baseline across the evaluated datasets (Figure 27). This trend holds across several assay
categories in ProteinGym and for most protein targets in BindingGYM.
Our models may have encountered related protein sequences or experimental measurements during
training, so their predictions may not meet the same zero-shot criteria as the ESM2 baseline.
Nevertheless, the consistently strong performance across datasets and assay types suggests that
GPT models have learned patterns relevant to protein sequence–function relationships.


6     How Does GPT Address Problems in Protein Biology?

Across the examples in Appendix E, the models often proposed a candidate, checked it with calcu-
lations they implemented in code, and revised it when the checks exposed a problem. The examples
below show what guided those decisions in each task.


6.1     Structure Design

Across minibinder design, motif scaﬀolding, and topology-conditioned backbone design, the models
translated structural requirements into explicit geometric plans and used custom code to construct
and reﬁne candidate backbones. Geometric and chemical checks guided candidate selection and
local repairs, with temporary models of side chains or cofactors sometimes used to assess packing
and proposed interactions. This iterative process allowed the models to revise both their candidate
structures and the assumptions guiding their construction.


6.1.1    Minibinder Design

Models commonly approached binder design through three stages: identifying a suitable arrange-
ment at the target surface, constructing and comparing candidate scaﬀolds, and reﬁning the selected
structure. See Appendix E.1.1 for details. They began by inspecting the speciﬁed target patch and
deﬁning a local coordinate frame for binder placement. In one IL-7Rα trajectory, surface inspection
supported the model’s hypothesis that a recognition helix could pack along a hydrophobic ridge
near Tyr159, motivating tests of helix caps that controlled how the backbone turned away from
this interface.
Once an arrangement had been proposed, the models built helices and β-hairpins from peptide bond
lengths, bond angles, and backbone torsions, then joined these elements with short connectors. For
some PD-L1 examples, the model searched a loop library for connectors that matched both the
positions and orientations of adjacent helix endpoints. Local tests helped reﬁne these construction

                                                40

## Page 41

Figure 27. Variant-eﬀect prediction measured by Spearman correlation between predicted and experi-
mental variant rankings versus log2 (mean completion tokens). Results are shown across four datasets, by
ProteinGym assay category, and by BindingGYM target category. Points show means ±1 standard error;
dashed lines and gray distributions show ESM2 means and score distributions, with higher correlations
indicating better ranking performance.




                                                  41

## Page 42

rules: in some VEGF-A examples, an initial turn test accepted no fragments, but a repeated
test returned accepted alternatives after the model revised both the acceptor oﬀset and backbone
torsions. The resulting scaﬀolds were compared using custom criteria for target contacts, steric
overlap, internal packing, torsional strain, and polar interactions.
The ﬁnal stage combined sequence choices with structural reﬁnement. In several trajectories, the
models alternated between amino acid and side-chain conformation choices and continuous coordi-
nate adjustments (even though they were not explicitly asked to construct side chains), allowing
sequence and structure to accommodate one another. In some VEGF-A examples, the model
rejected a Gln62 option despite a 2.90 Å target contact because it judged the side-chain angle
strained, and returned to a Lys62 candidate. For TrkA, it selected candidate 34 over a lower-
scoring alternative based on its stated helix/core preference, then reduced a custom steric-overlap
diagnostic from 0.337 to 0.101 Å through local reﬁnement. Before submission, the models checked
peptide continuity, preservation of the supplied target, and interface contacts, completing a process
in which structural hypotheses were repeatedly tested and revised through geometric and chemical
calculations.


6.1.2   Motif Scaﬀolding

The model builds a complete protein backbone by choosing a supporting fold, connecting the
supplied fragments, and reﬁning the surrounding geometry and packing. See Appendix E.1.2 for
the details. The motif coordinates act as ﬁxed anchors; some residue identities are also ﬁxed, while
other positions remain designable. The model examines sequence patterns, backbone angles, and
side-chain positions to decide whether helices, sheets, or a mixture can support the motif. For
example, the four helical fragments in 1BCF (Frolow et al. 1994) guide construction of a compact
helical bundle.
The model then searches for an order and length for the connecting segments that will join every
fragment within the required total chain length. In 1BCF, this search selects the fragment order D–
C–A–B and connects turns of 3, 5, and 3 residues, producing a 125-residue chain. Custom numerical
code places backbone atoms using bond lengths, angles, and rotations, then reﬁnes candidate chains
by penalizing atomic overlaps and distorted peptide geometry. Local checks prompt further repairs,
such as bringing two computed copies of a junction into agreement or correcting an atom index in
a geometric calculation.
Temporary side-chain models test whether the scaﬀold leaves room for packing and can accom-
modate proposed polar or sulfur contacts (again even though they were not explicitly asked to
construct side chains). In 5WN9 (Fedechkin et al. 2018), the model ﬁts a new cysteine side chain
toward a ﬁxed cysteine using an S–S distance target of 2.038 Å, then includes the ﬁtted atoms in
the saved structure. Before submission, it veriﬁes residue count, chain continuity, required atoms,
and exact preservation of the supplied motif coordinates. Later sequence design and refolding assess
backbone and motif recovery; biological function remains untested.


6.1.3   Topology-Conditioned Backbone Design

In general, the model turned a structural classiﬁcation and a requested chain length into a protein
backbone through a sequence of planning, coordinate construction, numerical search, and geometric
checks. See Appendix E.1.3 for details. It began by interpreting the CATH label as a possible

                                                 42

## Page 43

arrangement of helices and β-strands, then decided their order along the chain and how they should
pack together. For example, the YaeB-like design used a ﬁve-stranded β-sheet with two helices,
while the ubiquitin-like design used a β-sheet wrapped around a helix. These fold interpretations
provided working hypotheses that narrowed the structures the model needed to explore.
The model then wrote code to turn its plan into three-dimensional coordinates using bond lengths,
bond angles, and backbone torsion angles, which control how the chain bends and twists. It
constructed helices and strands, positioned them relative to one another, and generated or searched
for loops that could connect them. The planned arrangement also became a set of numerical
constraints: in the ubiquitin-like example, the model speciﬁed which strands should pair and which
backbone atoms should form hydrogen bonds. In the Gal4-like example, it introduced temporary
zinc and sulfur positions to guide the geometry, then omitted these temporary atoms from the
submitted backbone. It searched alternative conformations using scores that balanced the intended
contacts against atomic overlap, unfavorable local geometry, and packing.
As a ﬁnal step, the model inspected the candidates using concrete measurements, including in-
teratomic distances, torsion angles, and contact counts, and used these checks to identify local
problems. In the Gal4-like example, short sulfur contacts raised a steric concern, leading the model
to change a helix boundary and a cysteine orientation before checking the metal-site geometry
again. The ﬁnal choice could combine numerical ranking with inspection of the resulting structure,
including tradeoﬀs between competing geometric objectives. Finally, the model wrote the selected
backbone to a PDB ﬁle and checked properties such as residue count, required backbone atoms,
chain continuity, and ﬁle formatting.


6.2     Sequence Design

Across protein and antibody inverse folding, the models combined prior sequence knowledge with cal-
culations tailored to the supplied backbone. Candidate residues and motifs were evaluated through
checks of local geometry, side-chain packing, and chemical interactions, which could prompt revi-
sions to initial choices. The ﬁnal sequences reﬂected a balance between sequence-based expectations
and structural scores, including cases where the two favored diﬀerent residues.


6.2.1    Inverse Folding

The model generates amino-acid sequences from supplied protein backbones by combining protein-
family hypotheses, candidate sequence fragments, and structural calculations. For details, see
Appendix E.2.1.
The process begins by examining features such as helix and strand arrangement, chain similarity,
and local backbone geometry. These observations can suggest a protein family or fold, which
the model uses to enter a candidate sequence, select a sequence preﬁx, or propose characteristic
residues at particular sites. The proposal is then made compatible with the input: candidate
sequences are cropped or aligned to the backbone length, separate blocks are joined, and selected
residue identities are ﬁxed or given higher preference. For example, some data points combine a
stored sequence preﬁx with a separately constructed tail, while others impose candidate cysteine
pairs or metal-coordinating residues as starting assumptions.
The model then evaluates or reﬁnes these choices using calculations of side-chain packing, hydrogen


                                                43

## Page 44

bonding, solvation, residue contacts, or local geometric ﬁt. In several examples, it averages residue
preferences from multiple calculations and selects the highest-scoring amino acid at each position;
in others, most letters come from an entered template and the calculations assess only selected
sites. Final sequences are assembled through explicit operations such as joining blocks, removing
terminal residues, copying a shared sequence across chains, or replacing individual letters. These
checks support the construction of a candidate, while protein-family assignments and imposed
motifs remain hypotheses; the ﬁnal evaluation separately measures exact agreement with the native
sequence.


6.2.2    Inverse Folding With Antibodies

Examples of how the model chose residues for masked antibody loops appear in Appendix E.2.2. It
ﬁrst used the visible antibody framework and familiar sequence motifs to suggest initial candidates,
then examined the backbone geometry to narrow the choices at individual positions. For example,
in 1DL7 (Brown et al. 2000), adding a trial side-chain carbon at heavy chain position 53 produced a
clash with the backbone, supporting glycine, which lacks that carbon. Geometric checks and motif
preferences guided further substitutions, changing the second heavy chain loop from WAGGS to
WGDGS and ﬁnally WGDGN.
To compare candidates, the model wrote custom code that sampled side-chain orientations and
scored their packing and contacts with nearby atoms. In 3S35 (Franklin et al. 2011), it ﬁtted a
scoring function using visible residues, checked its predictions at positions excluded from ﬁtting,
and repaired a memory error in the code linking Python and C before rerunning the search. Some
calculations also accounted for interactions between candidate choices: in 4ZD3 (Chen et al. 2015),
the model repeatedly updated candidate weights based on compatibility between neighboring posi-
tions, so a choice at one position could change the ranking at another. The structural environment
supplied further evidence; in 5E08 (Shao et al. 2016), for example, the model evaluated contacts
between proposed side chains and water molecules or RNA phosphates already present in the
structure.
These calculations could prompt the model to reconsider an earlier assumption, while sequence
motifs continued to inﬂuence the ﬁnal choice. In 5T1D (Sathiyamoorthy et al. 2016), a clash led
the model to remove a restriction that allowed only proline at one position, reopening the search to
other amino acids. It ultimately selected methionine based on a motif preference, despite tyrosine
having the better local score. This example illustrates how the ﬁnal sequence could reﬂect both
structural calculations and sequence-based expectations, including cases where the two favored
diﬀerent residues.


6.3     Structure Prediction

Across structure prediction and docking, the models used sequence patterns, biological context,
and geometric constraints to narrow the search for plausible structures. They then generated and
compared candidates with custom code, using local chemistry and agreement among candidates to
guide reﬁnement. The available constraints shaped this process: ﬁxed antibody frameworks and
supplied docking partners restricted the search, whereas monomer prediction required the models
to propose a global fold from sequence.



                                                 44

## Page 45

6.3.1   Monomer Structure Prediction

The model used sequence clues to infer the overall fold in the examples in Appendix E.3.1. It ﬁrst
used repeated sequences, recognizable motifs, and recalled features of protein families to decide how
helices and sheets might be arranged. In 6I3B (Mylemans et al. 2020), six identical repeats of 42
residues suggested a sixfold structure, so the model built one unit and copied it using 60◦ rotations.
In 1WDY (Tanaka et al. 2004), an ankyrin repeat hypothesis organized the chain into eight units,
each containing a pair of helices. For the elongated 3TIP structure (Gruszka et al. 2012), the
model built overlapping fragments, rotated and translated them until their shared regions matched,
and used guide points along the long axis to keep the assembled chain extended.
The model then expressed its structural plan as numerical rules that custom code could evaluate,
including preferred backbone angles, strand pairings, hydrogen-bond distances, and penalties for
overlapping atoms. Several examples favored backbone N–O distances near 3 Å to support hydrogen
bonds between strands. In 2WJH (Köster et al. 2009), the model used assumed contacts with a
nucleotide and magnesium to bring distant parts of the sequence into one pocket: it targeted 2.98 Å
between Lys16 and a phosphate oxygen, 2.12 Å between Ser17 and magnesium, and 2.89 and 2.92
Å for two Asp119–guanine contacts. Its search code generated alternatives by rotating backbone
bonds, shifting which residues paired across strands, and recombining previously built fragments;
the 2WJH example ran 12 searches of 562 trials before ranking candidates.
Finally, the model used agreement among candidates to guide reﬁnement, applying stronger re-
straints to consistent core regions and weaker restraints to variable loops. It also inspected local
geometry when choosing among candidates: in 1G2B (Berisio et al. 2001), it selected a less
strained loop around proline 20 despite that candidate having a less favorable internal score. In
4Y0A (Sutton et al. 2015), it added a preference for an Arg143 contact that overrode the earlier
score advantage of an Arg137 alternative. Before submission, the model checked that the chain
remained connected, identiﬁed unusually close atomic contacts, adjusted local geometry, and wrote
the complete N, Cα, C, and O backbone for comparison with the withheld reference structure.


6.3.2   CDR Structure Prediction

Examples of CDR structure prediction appear in Appendix E.3.2. The ﬁxed framework supplied the
central constraint: each missing loop had to connect two existing chain ends. Using the framework
PDB and Chothia numbering (Chothia and Lesk 1987), the model located each gap and used
its ﬂanking N, Cα, and C atoms to deﬁne the required endpoint positions and chain directions.
Within these constraints, it sampled backbone angles (ϕ and ψ) according to residue type; in
1GPO (Schiweck and Skerra 1997), it also speciﬁed a cis peptide preference before L3 Pro95 (ω =
0◦ ).
Candidate construction was guided by both geometric compatibility and chemical scoring. Some
searches grew shorter fragments from both ends, matched their positions and orientations at an
internal junction, and adjusted backbone rotations to reduce closure error. In 1CIC (Bentley et
al. 1990), the H3 generator was conﬁgured for 120,000 draws and 7,200 entries for reﬁnement,
while the execution log directly reported 3,798 retained candidates. For detailed scoring, the
model temporarily constructed side chains and assessed atomic crowding, packing, hydrogen-bond
geometry, charge interactions, and geometric estimates of water access. In 1MIM (Mikol 1996), for
example, 86 probe directions at radii of 2.95 and 3.24 Å from polar atoms were used to estimate


                                                 45

## Page 46

access to water.
Candidate selection and reﬁnement combined numerical scores with structural judgment and ex-
plicit checks of the resulting geometry. Random score perturbations encouraged exploration, and
diversity ﬁlters retained diﬀerent loop shapes; clustering or weighted coordinate averages then sum-
marized agreement among candidates. In 2C1O (Parkkinen et al. 2006), the model favored a
proposed Asn–Gly turn with Gly30D at ϕ ≈ +90◦ , even though that candidate had a worse in-
ternal score. Selected loops were reﬁned individually or jointly, with additional distance penalties
targeting close contacts and poor connections to the framework. In 1PSK (Pichla et al. 1997),
reoptimization after several score changes, including backbone/Cβ repulsion, increased the Asn52
N–Gly56 O separation from 2.62 to 2.87 Å. In examples with explicit ﬁnal validation, the model
checked the written backbone PDB for residue identities, framework preservation, C–N distances
between consecutive residues, and unusually short nonadjacent contacts.


6.3.3   Protein Docking

The model assembled protein complexes from separate backbone structures by solving a sequence
of smaller problems. See Appendix E.3.3 for the details. It ﬁrst proposed which surfaces should
meet, then rotated and translated each chain without changing its backbone, rebuilt missing side
chains, and checked the resulting geometry.
Across these examples, biological hypotheses and geometric constraints narrowed the docking search
to a manageable set of candidate poses. In the 1BGS example, a barnase–barstar hypothesis
(Guillet et al. 1993) focused the search on complementary charged patches, with basic Arg/Lys
residues facing acidic Asp/Glu residues. A coarse search used 980 starts, followed by ranking
68 detailed poses. In the 4Y0Y example (Ye et al. 2015), the model used a trypsin–inhibitor
hypothesis and aimed Lys15 toward an acidic pocket and its carbonyl oxygen toward the oxyanion
hole, a region that stabilizes negative charge. Symmetry simpliﬁed the geometry: the 2DWS
trimer example (Jacobson et al. 2007) ﬁxed a 120◦ rotation and optimized two translations, while
the 6REX membrane example (Kovalev et al. 2019) used the ends of seven proposed helices to
deﬁne a membrane frame before adjusting the axis and tilt of a ﬁvefold assembly. Depending
on the example, candidate placements were compared by matching protein shapes on grids or by
repeated local optimization, with attractive contact terms and penalties for atomic overlap.
After selecting promising placements, the model sampled rotamers (i.e., common conformations
of side chains) and relaxed local geometry using terms for atomic overlap, charge, solvation, and
hydrogen bonding. Some examples also added conﬁgured disulﬁde targets or virtual metal and
cofactor sites to represent hypothesized chemistry. Chemical inspection could override a small
score advantage: in an intermediate comparison from 6REX, the model favored a Ser70 orientation
(PDB Ser68) with a slightly worse custom score because it reduced oxygen crowding. The 2WYT
example, guided by a SOD1 hypothesis (Antonyuk et al. 2010), compared nearly tied Ile113 packing
states, while the 4FP5 example, guided by a toxin pentamer hypothesis (Cody et al. 2012), found
that diﬀerent objectives favored diﬀerent copy orders.


6.3.4   Blind Docking

In blind docking, clues about the binding site and ligand chemistry helped the model decide which
poses to test. For details, see Appendix E.3.4.

                                                46

## Page 47

The initial clues diﬀered across examples: the Ala80 kinase hinge guided placement in 6ZCY (Read
2020), magnesium ions and the ANP cofactor provided geometric targets in 7UY4 (Reeve et al.
2022), and supplied cysteine attachment sites constrained the covalent examples 5MAJ (Giroud
et al. 2017) and 5F2E (Patricelli et al. 2016). The model then wrote scripts to search ligand
positions and orientations, rotate ﬂexible bonds, and test protonation or tautomer states, using
RDKit (RDKit n.d.)2 to generate ligand shapes and MMFF (Merck Molecular Force Field; Hal-
gren 1996) molecular mechanics to reduce internal strain. Custom scoring terms favored hydrogen
bonds, metal coordination, and plausible covalent geometry while penalizing overlapping atoms
and strained bonds. The model compared competing solutions, including 7BJJ (Williamson et al.
2021) tautomers with the ring hydrogen on N6 or N7 and average structures representing distinct
groups of sampled poses in 7UY4.
Reﬁnement incorporated information from multiple candidates: in 7BJJ, the model rebuilt side
chains and used a target combining 79% of the ensemble mean with 21% of the leading docking
pose. It also addressed speciﬁc defects, for example, increasing the separation between Glu190 OE2
and water W3 from 2.18 to 2.44 Å to relieve a crowded contact in 5MAJ. In 5F2E, it ﬂagged an
amide nitrogen displaced from its expected plane in a charged result from hybrid quantum/classical
reﬁnement; the submitted pose came from a separate neutral branch.


7        Conclusion — Towards Programmable Molecular Design

The GPT-6 model series demonstrates strong intrinsic capabilities in protein biology, with a notable
exception in end-to-end structure prediction. Our protein design campaigns still rely on specialized
structure prediction models, particularly for ﬁltering candidates. We also acknowledge the decades
of experimental work and data curation that produced the biological datasets underpinning this
research, including protein structure data.
While lab testing remains a critical part of protein design, the intrinsic capabilities demonstrated
here provide a hint of a future where powerful models can shorten each round of design by providing
more control and ﬂexibility, and simultaneously reduce the total number of design-make-test cycles
by increasing the probability of success.
Our north star is to improve human outcomes by advancing models for programmable drug design.
Achieving this goal will require substantial additional progress. Most of our campaigns have focused
on binding. Our next priority is to optimize functional activity and potency in relevant cellular
and in vivo systems. Depending on the intended mechanism, this may involve receptor blockade,
immune eﬀector activity, or internalization. We must also optimize developability and speciﬁcity
while assessing and reducing immunogenicity risk. These goals will require creative experimental de-
signs and rigorous data collection. Finally, we aim to tackle challenging targets and expand beyond
VHHs and scFvs to include further modalities such as enzymes, hormones, cytokines, multispeciﬁc
antibodies, and macrocycles.
    2
        RDKit is included as a minimal coding tool.




                                                      47

## Page 48

8     Methods

8.1   Models and Evaluation Settings

We evaluated GPT-5.6, GPT-6, GPT-6.2 and internal models. In the standard setting for Sections
2–4, GPT could write and run code but could not call pretrained protein models or browse the
internet. Where indicated, we used specialized models after submission to assign sequences to
generated backbones, predict structures or score designs. The experimental campaigns used a
pre-release version of GPT-6.2.
For comparisons across inference budgets, we report the mean number of completion tokens gener-
ated per task at each setting. Comparisons at the highest budget use the highest setting evaluated
for each model and task. Appendix A gives the task scores and specialized-model references used
in the overview.


8.2   Benchmarks and Scoring

Protein inverse folding and monomer folding used experimental structures from the RCSB Protein
Data Bank (PDB, Berman et al. 2000) and predicted structures from the AlphaFold Database
(AFDB, Varadi et al. 2022). SAbDab (Dunbar et al. 2014) supplied antibody structures for the
inverse folding and docking benchmarks.
Sequence recovery is the fraction of evaluated positions that match the reference sequence. To
measure structural self-consistency, we refolded sequences with ESMFold2 (Candido et al. 2026)
and compared the predicted and reference backbones. For protein inverse folding, we also report
TM-score (Zhang and Skolnick 2004).
For backbone generation, we evaluated sequences assigned after submission by SolubleMPNN
(Goverde et al. 2024), LigandMPNN (Dauparas et al. 2025) or ProteinMPNN (Dauparas et al.
2022). A backbone passed if any one refold met all the criteria in the table, except in Figure 5A,
where we scored only the selected refold.
For MotifBench, we pooled successes across motifs and divided by the number of evaluable scaﬀolds.
For the internal model, a scaﬀold was evaluable if any refold passed or all eight had complete scores.
For each refold, we calculated two root-mean-square deviations (RMSDs) after separate least-
squares alignments. Motif RMSD compares the N, Cα and C atoms of the refolded motif with
those of the supplied motif. Scaﬀold self-consistency RMSD (scRMSD) compares all Cα atoms of
the refolded scaﬀold with those of the submitted backbone. To select the example structures in
Figure 8D, we applied the same cutoﬀs using N, Cα, C and O atoms for both comparisons.
For Figures 3A and 5A, we divided the number of successful backbones by the number of eligible
trials for each model and target. In Figure 3A, we weighted directional target-to-binder ipTM by
target segment length. Figure 3B reports global ipTM for the selected refold. For protein targets,
we measured binder Cα RMSD after aligning the targets and binder backbone RMSD over N, Cα,
C and O after aligning the binders.
We also computed ipSAE (Dunbrack 2025) for protein targets. The criteria below follow Pacesa et
al. (2025) for protein minibinders and Campbell et al. (2024) for protein inverse folding. Section
8.3 describes selection for experimental testing.


                                                 48

## Page 49

Benchmark                 Unit of evaluation      Computational success criteria
        Protein minibinders       Backbone, eight         Target-aligned RMSD < 5 Å,
                                  SolubleMPNN sequences   binder-only RMSD < 3 Å and
                                                          directional target-to-binder ipTM ≥
                                                          0.5
        RNA, DNA and              Backbone, eight         Global ipTM ≥ 0.5 and RMSD ≤ 5
        small-molecule            LigandMPNN sequences    Å for the selected refold. RMSD is
        minibinders                                       measured over binder Cα atoms after
                                                          target phosphate alignment for RNA
                                                          and DNA, or over ligand atoms after
                                                          binder backbone alignment for small
                                                          molecules.
        CATH-conditioned          Backbone, up to eight   Requested topology and backbone
        generation                ProteinMPNN sequences   RMSD < 2 Å after direct alignment
        Motif scaﬀolding          Scaﬀold, eight          Motif RMSD < 1.5 Å and scaﬀold
                                  ProteinMPNN sequences   scRMSD < 2 Å
        Protein inverse           Target with RMSD        Backbone self-consistency RMSD < 2
        folding                   available for every     Å for every required chain
                                  required chain
        Antibody inverse          Antibody, complete      Mean self-consistency RMSD across
        folding                   tasks only              applicable CDRs < 2 Å



8.3   Selection for Experimental Testing

We evaluated each candidate complex with ESMFold2 (Candido et al. 2026), Boltz-2 (Passaro et
al. 2025), and OpenDDE (Aureka AI OpenDDE project 2026). For a candidate to be eligible for
testing, at least two of the three models had to meet all structural criteria for that campaign. We
ranked eligible designs by mean ipSAE (Dunbrack 2025) across all three models, using the minimum
directional score for antibodies.

        Campaign                  Interface criteria      Backbone and sequence criteria
        De novo minibinders       Minimum ipSAE ≥ 0.50    Binder Cα RMSD < 2.2 Å after
        (Section 2.5)             and ipTM ≥ 0.5          target alignment
        Minibinder inverse        Minimum target-group    Binder Cα RMSD < 2.2 Å after
        folding (Section 3.3.1)   ipSAE ≥ 0.5             target alignment
        VHH inverse folding       Minimum directional     Binder backbone RMSD ≤ 4.0 Å
        (Section 3.3.2)           ipSAE ≥ 0.5             after target alignment and backbone
                                                          RMSD ≤ 2.0 Å for each heavy-chain
                                                          CDR after binder alignment
        Therapeutic antibody      Same as VHH inverse     Same RMSD criteria as VHH inverse
        redesign (Section         folding                 folding, plus substitutions at > 40%
        3.3.3)                                            of HCDR3 positions


Computational pass rates in Section 3.3 refer to ESMFold2 alone. Experimental hit rates are
the fraction of designs with a reported screening result that were classiﬁed as binders. Appendix
B describes single-dose biolayer interferometry (BLI) screening and the separate dose-response
measurements used to characterize binding aﬃnity.



                                                  49

## Page 50

Acknowledgements

We gratefully acknowledge Laurance Fauconnet, Jyoti Sheldon, Shrikala Kashyap, Chris Butcher,
Amelia Liu, Yunyun Wang, Feitong Yang, Daniel Wolf, Maxine Mackintosh, Chris Hayduk, Ashoka
Rajendra, David Yang, Ahmed El-Kishky, Edmund Wong, Tongzhou Wang, and the entire team
at OpenAI for their support throughout this project. We also thank Ido Calman, Zeynep Onder,
and Hamed Shaykhalishahi at Onava for their contributions to our protein design campaign.


References

A-Alpha Bio. 2025. “Open Protein–Protein Interaction Aﬃnity Datasets with AlphaSeq.”
   Hugging Face. https://huggingface.co/datasets/aalphabio/open-alphaseq.
Abramson, J., J. Adler, J. Dunger, et al. 2024. “Accurate Structure Prediction of Biomolecular
  Interactions with AlphaFold 3.” Nature 630: 493–500.
  https://doi.org/10.1038/s41586-024-07487-w.
Adams, Chloe S., Hyojin Kim, Abigail E. Burtner, et al. 2025. “De Novo Design of Protein
  Minibinder Agonists of TLR3.” Nature Communications 16: 1234.
  https://doi.org/10.1038/s41467-025-56369-w.
Agarwal, Aditya A., James Harrang, David Noble, et al. 2025. “AlphaBind, a Domain-Speciﬁc
  Model to Predict and Optimize Antibody–Antigen Binding Aﬃnity.” mAbs 17 (1): 2534626.
  https://doi.org/10.1080/19420862.2025.2534626.
Antonyuk, Svetlana, Richard W. Strange, and S. Samar Hasnain. 2010. “Structural Discovery of
   Small Molecule Binding Sites in Cu–Zn Human Superoxide Dismutase Familial Amyotrophic
   Lateral Sclerosis Mutants Provides Insights for Lead Optimization.” Journal of Medicinal
   Chemistry 53 (3): 1402–6. https://doi.org/10.1021/jm9017948.
Arora, Rohit Krishan, Leo Tianlai Chen, Melissa Du, Debora Marks, and George Church. 2026.
  “PG-LLM: Benchmarking General-Purpose Language Models for Protein Variant Ranking.”
   Preprint. bioRxiv. https://doi.org/10.64898/2026.07.27.741045.
Aureka AI OpenDDE project. 2026. “Folding, Reasoning, and Scaling with Open-Source Drug
   Discovery Engine.” Preprint 2607.03787. July 4. arXiv.
   https://doi.org/10.48550/arXiv.2607.03787.
Basu, Sankar, and Björn Wallner. 2016. “DockQ: A Quality Measure for Protein-Protein Docking
   Models.” PLOS ONE 11 (8): e0161879. https://doi.org/10.1371/journal.pone.0161879.
Bentley, G. A., G. Boulot, M. M. Riottot, and R. J. Poljak. 1990. “Three-Dimensional Structure
   of an Idiotope-Anti-Idiotope Complex.” Nature 348 (6298): 254–57.
   https://doi.org/10.1038/348254a0.
Berisio, R., A. Viguera, L. Serrano, and M. Wilmanns. 2001. “Atomic Resolution Structure of a
   Mutant of the Spectrin SH3 Domain.” Acta Crystallographica Section D: Biological
   Crystallography 57 (2): 337–40. https://doi.org/10.1107/S090744490001581X.
Berman, Helen M., John Westbrook, Zukang Feng, et al. 2000. “The Protein Data Bank.”


                                               50

## Page 51

Nucleic Acids Research 28 (1): 235–42. https://doi.org/10.1093/nar/28.1.235.
Brown, M., M. A. Schumacher, G. D. Wiens, R. G. Brennan, and M. B. Rittenberg. 2000. “The
   Structural Basis of Repertoire Shift in an Immune Response to Phosphocholine.” Journal of
   Experimental Medicine 191 (12): 2101–12. https://doi.org/10.1084/jem.191.12.2101.
Butcher, Jasper, Jie Chen, Andrew Hunt, et al. 2026. “Reliable and Eﬃcient Agentic Protein
   Design with Toolset Harnessing.” Preprint. October 20. bioRxiv.
   https://doi.org/10.64898/2026.10.19.759896.
Butcher, Jasper, Rohith Krishna, Raktim Mitra, et al. 2026. “Atomic Functional Site Scaﬀolding
   in Biopolymers with RFdiﬀusion3.” Science, October 15, eaeh2982.
   https://doi.org/10.1126/science.aeh2982.
Buttenschoen, Martin, Garrett M. Morris, and Charlotte M. Deane. 2024. “PoseBusters:
   AI-Based Docking Methods Fail to Generate Physically Valid Poses or Generalise to Novel
   Sequences.” Chemical Science 15 (9): 3130–39. https://doi.org/10.1039/D3SC04185A.
Calman, Ido, Hamed Shaykhalishahi, Puwanat Sangkhapreecha, and Sharrol Bachas. 2025.
  “Iterative Epitope Expansion Enables Structure-Guided de Novo Design of IgE-Binding
   Miniproteins Targeting the FcϵRI Interface.” Preprint. December 27.
   bioRxiv.https://doi.org/10.64898/2025.12.27.696647
Campbell, Andrew, Jason Yim, Regina Barzilay, Tom Rainforth, and Tommi Jaakkola. 2024.
  “Generative Flows on Discrete State-Spaces: Enabling Multimodal Flows with Applications to
  Protein Co-Design.” Proceedings of the 41st International Conference on Machine Learning,
  Proceedings of Machine Learning Research, vol. 235: 5453–512.
  https://proceedings.mlr.press/v235/campbell24a.html.
Candido, Salvatore, Thomas Hayes, Alexander Derry, et al. 2026. “Language Modeling
  Materializes a World Model of Protein Biology.” Preprint. June 4. bioRxiv.
  https://doi.org/10.64898/2026.06.03.729735.
Cao, Longxing, Brian Coventry, Inna Goreshnik, et al. 2022. “Design of Protein-Binding Proteins
   from the Target Structure Alone.” Nature 605 (7910): 551–60.
   https://doi.org/10.1038/s41586-022-04654-9.
Chen, Xi, Kathrin Hnida, Melissa Ann Graewert, et al. 2015. “Structural Basis for Antigen
  Recognition by Transglutaminase 2-Speciﬁc Autoantibodies in Celiac Disease.” Journal of
  Biological Chemistry 290 (35): 21365–75. https://doi.org/10.1074/jbc.M115.669895.
Chevalier, Aaron, Daniel-Adriano Silva, Gabriel J. Rocklin, et al. 2017. “Massively Parallel de
  Novo Protein Design for Targeted Therapeutics.” Nature 550 (7674): 74–79.
  https://doi.org/10.1038/nature23912.
Cho, Yehlin, Martin Pacesa, Zhidian Zhang, Bruno E. Correia, and Sergey Ovchinnikov. 2025.
  “Boltzdesign1: Inverting All-Atom Structure Prediction Model for Generalized Biomolecular
  Binder Design.” Preprint. April 6. bioRxiv. https://doi.org/10.1101/2025.04.06.647261.
Chothia, Cyrus, and Arthur M. Lesk. 1987. “Canonical Structures for the Hypervariable Regions
  of Immunoglobulins.” Journal of Molecular Biology 196 (4): 901–17.
  https://doi.org/10.1016/0022-2836(87)90412-8.



                                                51

## Page 52

Claude Science, and Amir Shanehsazzadeh. 2026. Autonomous de Novo Protein Binder Design
   with Claude. Technical report. Anthropic.
   https://assets.claude.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf.
Cody, Vivian, Jim Pace, Hesham F. Nawar, et al. 2012. “Structure-Activity Correlations of
  Variant Forms of the B Pentamer of Escherichia coli Type II Heat-Labile Enterotoxin LT-IIb
  with Toll-Like Receptor 2 Binding.” Acta Crystallographica Section D: Biological
  Crystallography 68 (12): 1604–12. https://doi.org/10.1107/S0907444912038917.
Corso, Gabriele, Arthur Deng, Benjamin Fry, Nicholas Polizzi, Regina Barzilay, and Tommi
   Jaakkola. 2024. “Deep Conﬁdent Steps to New Pockets: Strategies for Docking
   Generalization.” International Conference on Learning Representations.
   https://doi.org/10.48550/arXiv.2402.18396.
Corso, Gabriele, Hannes Stärk, Bowen Jing, Regina Barzilay, and Tommi Jaakkola. 2023.
  “DiﬀDock: Diﬀusion Steps, Twists, and Turns for Molecular Docking.” International
   Conference on Learning Representations. https://doi.org/10.48550/arXiv.2210.01776.
Craig, Nathaniel. 2026. “A Gauge-Invariant Measure for Lattice Chiral Fermions.” Preprint.
   October 6. arXiv. https://doi.org/10.48550/arXiv.2610.09093.
Dauparas, Justas, I. Anishchenko, N. Bennett, et al. 2022. “Robust Deep Learning–Based Protein
  Sequence Design Using ProteinMPNN.” Science 378 (6615): 49–56.
  https://doi.org/10.1126/science.add2187.
Dauparas, Justas, Gyu Rie Lee, Robert Pecoraro, et al. 2025. “Atomic Context-Conditioned
  Protein Sequence Design Using LigandMPNN.” Nature Methods 22 (4): 717–23.
  https://doi.org/10.1038/s41592-025-02626-1.
Didi, Kieran, Sarah Alamdari, Alex Xijie Lu, et al. 2026. “FLIP2: Expanding Protein Fitness
   Landscape Benchmarks for Real-World Machine Learning Applications.” Proceedings of the
   43rd International Conference on Machine Learning, Proceedings of Machine Learning
   Research, vol. 306: 24724–77. https://proceedings.mlr.press/v306/didi26a.html.
Dreyer, Frédéric A., Daniel Cutting, Constantin Schneider, Henry Kenlay, and Charlotte M.
   Deane. 2023. “Inverse Folding for Antibody Sequence Design Using Deep Learning.” 2023
   ICML Workshop on Computational Biology.
   https://icml-compbio.github.io/2023/papers/WCBICML2023_paper61.pdf.
Du, Siyuan, Rachael C. Kretsch, Jacob Parres-Gold, et al. 2024. “Conformational Ensembles
   Reveal the Origins of Serine Protease Catalysis.” Preprint 2024.02.28.582624v2. March 5.
   bioRxiv. https://doi.org/10.1101/2024.02.28.582624.
Dunbar, James, Konrad Krawczyk, Jinwoo Leem, et al. 2014. “SAbDab: The Structural Antibody
  Database.” Nucleic Acids Research 42 (D1): D1140–46. https://doi.org/10.1093/nar/gkt1043.
Dunbrack, Roland L., Jr. 2025. “Rēs ipSAE Loquuntur: What’s Wrong with AlphaFold’s ipTM
  Score and How to Fix It.” Preprint. February 14. bioRxiv.
  https://doi.org/10.1101/2025.02.10.637595.
Evans, Richard, Michael O’Neill, Alexander Pritzel, et al. 2021. “Protein Complex Prediction
   with AlphaFold-Multimer.” Preprint. October 4. bioRxiv.
   https://doi.org/10.1101/2021.10.04.463034.


                                              52

## Page 53

Fedechkin, Stanislav O., Natasha L. George, Jacob T. Wolﬀ, Lawrence M. Kauvar, and Rebecca
   M. DuBois. 2018. “Structures of Respiratory Syncytial Virus G Antigen Bound to Broadly
   Neutralizing Antibodies.” Science Immunology 3 (21): eaar3534.
   https://doi.org/10.1126/sciimmunol.aar3534.
Franklin, Matthew C., Elizabeth C. Navarro, Yujie Wang, et al. 2011. “The Structural Basis for
   the Function of Two Anti-VEGF Receptor 2 Antibodies.” Structure 19 (8): 1097–1107.
   https://doi.org/10.1016/j.str.2011.01.019.
Frolow, F., A. J. Kalb, and J. Yariv. 1994. “Structure of a Unique Twofold Symmetric
   Haem-Binding Site.” Nature Structural Biology 1 (7): 453–60.
   https://doi.org/10.1038/nsb0794-453.
Geﬀner, Tomas, Kieran Didi, Zuobai Zhang, et al. 2025. “Proteína: Scaling Flow-Based Protein
  Structure Generative Models.” International Conference on Learning Representations.
  https://openreview.net/forum?id=TVQLu34bdw.
Gelman, Sam, Bryce Johnson, Chase R. Freschlin, et al. 2025. “Biophysics-Based Protein
   Language Models for Protein Engineering.” Nature Methods 22 (9): 1868–79.
   https://doi.org/10.1038/s41592-025-02776-2.
Giroud, Maude, Jakov Ivkovic, Mara Martignoni, et al. 2017. “Inhibition of the Cysteine
   Protease Human Cathepsin L by Triazine Nitriles: Amide···Heteroarene π-Stacking
   Interactions and Chalcogen Bonding in the S3 Pocket.” ChemMedChem 12 (3): 257–70.
   https://doi.org/10.1002/cmdc.201600563.
Goverde, Casper A., Martin Pacesa, Nicolas Goldbach, et al. 2024. “Computational Design of
  Soluble and Functional Membrane Protein Analogues.” Nature 631 (8020): 449–58.
  https://doi.org/10.1038/s41586-024-07601-y.
Greisen, Per Jr., Li Yi, Rong Zhou, et al. 2023. “Computational Design of N-Linked Glycans for
   High Throughput Epitope Proﬁling.” Protein Science 32 (10): e4726.
   https://doi.org/10.1002/pro.4726.
Gruszka, Dominika T., Justyna A. Wojdyla, Richard J. Bingham, et al. 2012. “Staphylococcal
   Bioﬁlm-Forming Protein Has a Contiguous Rod-Like Structure.” Proceedings of the National
   Academy of Sciences 109 (17): E1011–18. https://doi.org/10.1073/pnas.1119456109.
Guillet, V., A. Lapthorn, R. W. Hartley, and Y. Mauguen. 1993. “Recognition between a
   Bacterial Ribonuclease, Barnase, and Its Natural Inhibitor, Barstar.” Structure 1 (3): 165–76.
   https://doi.org/10.1016/0969-2126(93)90018-C.
Halgren, Thomas A. 1996. “Merck Molecular Force Field. I. Basis, Form, Scope, Parameterization,
   and Performance of MMFF94.” Journal of Computational Chemistry 17 (5–6): 490–519. https
   ://doi.org/10.1002/(SICI)1096-987X(199604)17:5/6%3C490::AID-JCC1%3E3.0.CO;2-P.
Hayes, Thomas, Roshan Rao, Halil Akin, et al. 2024. “Simulating 500 Million Years of Evolution
  with a Language Model.” Preprint. July 2. bioRxiv.
   https://doi.org/10.1101/2024.07.01.600583.
Hong, Yuan, Yingcai Feng, Hanzi Sun, et al. 2021. “Tislelizumab Uniquely Binds to the CC′
  Loop of PD-1 with Slow-Dissociated Rate and Complete PD-L1 Blockage.” FEBS Open Bio 11
  (3): 782–92. https://doi.org/10.1002/2211-5463.13102.


                                               53

## Page 54

Huang, Kexin, Serena Zhang, Hanchen Wang, et al. 2026. “Autonomous Biomedical Research
  with an Artiﬁcial Intelligence Agent.” Science 393 (6813): eadz4351.
  https://doi.org/10.1126/science.adz4351.
Ingraham, John B., Max Baranov, Zak Costello, et al. 2023. “Illuminating Protein Space with a
   Programmable Generative Model.” Nature 623 (7989): 1070–78.
   https://doi.org/10.1038/s41586-023-06728-8.
Issafras, Hassan, Shilong Fan, Chi-Ling Tseng, et al. 2021. “Structural Basis of HLX10 PD-1
    Receptor Recognition, a Promising Anti-PD-1 Antibody Clinical Candidate for Cancer
    Immunotherapy.” PLOS ONE 16 (12): e0257972.
    https://doi.org/10.1371/journal.pone.0257972.
Jacobson, Frida, Arthur Pistorius, Daniel Farkas, et al. 2007. “pH Dependence of Copper
   Geometry, Reduction Potential, and Nitrite Aﬃnity in Nitrite Reductase.” Journal of
   Biological Chemistry 282 (9): 6347–55. https://doi.org/10.1074/jbc.M605746200.
Jiang, Lin, Eric A. Althoﬀ, Fernando R. Clemente, et al. 2008. “De Novo Computational Design
   of Retro-Aldol Enzymes.” Science 319 (5868): 1387–91.
   https://doi.org/10.1126/science.1152692.
Jiménez-García, Brian, Jorge Roel-Touris, Miguel Romero-Durana, Miquel Vidal, Daniel
   Jiménez-González, and Juan Fernández-Recio. 2018. “LightDock: A New Multi-Scale
   Approach to Protein–Protein Docking.” Bioinformatics 34 (1): 49–55.
   https://doi.org/10.1093/bioinformatics/btx555.
Jumper, John, Richard Evans, Alexander Pritzel, et al. 2021. “Highly Accurate Protein Structure
   Prediction with AlphaFold.” Nature 596 (7873): 583–89.
   https://doi.org/10.1038/s41586-021-03819-2.
Kabsch, Wolfgang. 1976. “A Solution for the Best Rotation to Relate Two Sets of Vectors.” Acta
  Crystallographica Section A 32 (5): 922–23. https://doi.org/10.1107/S0567739476001873.
Kandathil, Shaun M., Andy M. Lau, Daniel W. A. Buchan, and David T. Jones. 2025. “Foldclass
  and Merizo-Search: Scalable Structural Similarity Search for Single- and Multi-Domain
  Proteins Using Geometric Learning.” Bioinformatics 41 (5): btaf277.
  https://doi.org/10.1093/bioinformatics/btaf277.
Köster, Stefan, Mark Wehner, Christian Herrmann, Werner Kühlbrandt, and Ozkan Yildiz. 2009.
  “Structure and Function of the FeoB G-Domain from Methanococcus jannaschii.” Journal of
   Molecular Biology 392 (2): 405–19. https://doi.org/10.1016/J.JMB.2009.07.020.
Kovalev, Kirill, Vitaly Polovinkin, Ivan Gushchin, et al. 2019. “Structure and Mechanisms of
   Sodium-Pumping KR2 Rhodopsin.” Science Advances 5 (4): eaav2671.
   https://doi.org/10.1126/sciadv.aav2671.
Krasnow, Nicholas A., Joy A. Xu, Emily Zhang, et al. 2026. “AI-Redesigned Starting Points and
   Outcomes Enhance Protein Evolution.” Nature 657: 525–538.
   https://doi.org/10.1038/s41586-026-10820-0.
Lau, Andy M., Shaun M. Kandathil, and David T. Jones. 2023. “Merizo: A Rapid and Accurate
   Protein Domain Segmentation Method Using Invariant Point Attention.” Nature
   Communications 14 (1): 8445. https://doi.org/10.1038/s41467-023-43934-4.


                                               54

## Page 55

Lee, Jin Sub, and Philip M. Kim. 2025. “FlowPacker: Protein Side-Chain Packing with Torsional
   Flow Matching.” Bioinformatics 41 (3): btaf010.
   https://doi.org/10.1093/bioinformatics/btaf010.
Lieu, Ricky, Stephen Antonysamy, Zhanna Druzina, et al. 2020. “Rapid and Robust Antibody
   Fab Fragment Crystallization Utilizing Edge-to-Edge Beta-Sheet Packing.” PLOS ONE 15 (9):
   e0232311. https://doi.org/10.1371/journal.pone.0232311.
Lin, Zeming, Halil Akin, Roshan Rao, et al. 2023. “Evolutionary-Scale Prediction of
   Atomic-Level Protein Structure with a Language Model.” Science 379 (6637): 1123–30.
   https://doi.org/10.1126/science.ade2574.
Liu, Kefang, Shuguang Tan, Yan Chai, et al. 2017. “Structural Basis of Anti-PD-L1 Monoclonal
   Antibody Avelumab for Tumor Therapy.” Cell Research 27 (1): 151–53.
   https://doi.org/10.1038/cr.2016.102.
Lu, Wei, Jixian Zhang, Ming Gu, and Shuangjia Zheng. 2024. “BindingGYM: A Large-Scale
   Mutational Dataset Toward Deciphering Protein-Protein Interactions.” AI for New Drug
   Modalities at NeurIPS. https://openreview.net/forum?id=ZJkqmSgZeH.
Lu, Zhibing, Debra Dunaway-Mariano, and Karen N. Allen. 2008. “The Catalytic Scaﬀold of the
   Haloalkanoic Acid Dehalogenase Enzyme Superfamily Acts as a Mold for the Trigonal
   Bipyramidal Transition State.” Proceedings of the National Academy of Sciences 105 (15):
   5687–92. https://doi.org/10.1073/pnas.0710800105.
Mariani, Valerio, Marco Biasini, Alessandro Barbato, and Torsten Schwede. 2013. “lDDT: A
  Local Superposition-Free Score for Comparing Protein Structures and Models Using Distance
  Diﬀerence Tests.” Bioinformatics 29 (21): 2722–28.
  https://doi.org/10.1093/bioinformatics/btt473.
Masters, Matthew R., Amr H. Mahmoud, and Markus A. Lill. 2025. “Investigating Whether
  Deep Learning Models for Co-Folding Learn the Physics of Protein-Ligand Interactions.”
  Nature Communications 16: 8854. https://doi.org/10.1038/s41467-025-63947-5.
Meier, Joshua, Roshan Rao, Robert Verkuil, Jason Liu, Tom Sercu, and Alex Rives. 2021.
  “Language Models Enable Zero-Shot Prediction of the Eﬀects of Mutations on Protein
  Function.” Advances in Neural Information Processing Systems 34: 29287–303. https://papers
  .neurips.cc/paper_ﬁles/paper/2021/hash/f51338d736f95dd42427296047067694-Abstract.html.
Mikol, V. 1996. “Structure of the Fab Fragment of SDZ CHI621: A Chimeric Antibody against
   CD25.” Acta Crystallographica Section D: Biological Crystallography 52 (3): 534–42.
   https://doi.org/10.1107/S0907444996000704.
Mirabello, Claudio, and Björn Wallner. 2024. “DockQ v2: Improved Automatic Quality Measure
   for Protein Multimers, Nucleic Acids, and Small Molecules.” Bioinformatics 40 (10): btae586.
   https://doi.org/10.1093/bioinformatics/btae586.
Mylemans, Bram, Hiroki Noguchi, Els Deridder, Eveline Lescrinier, Jeremy R. H. Tame, and
  Arnout R. D. Voet. 2020. “Inﬂuence of Circular Permutations on the Structure and Stability
  of a Six-Fold Circular Symmetric Designer Protein.” Protein Science 29 (12): 2375–86.
  https://doi.org/10.1002/pro.3961.
Na, Zhenkun, Siok Ping Yeo, Sakshibeedu R. Bharath, et al. 2017. “Structural Basis for Blocking


                                              55

## Page 56

PD-1-Mediated Immune Suppression by Therapeutic Antibody Pembrolizumab.” Cell
   Research 27 (1): 147–50. https://doi.org/10.1038/cr.2016.77.
Notin, Pascal, Aaron Kollasch, Daniel Ritter, et al. 2023. “ProteinGym: Large-Scale Benchmarks
   for Protein Fitness Prediction and Design.” Advances in Neural Information Processing
   Systems 36: 64331–79. https://doi.org/10.52202/075280-2810.
OpenAI. 2026. “GPT-6 Astra: A New Generation of Intelligence.” OpenAI.
  https://openai.com/index/gpt-6-astra/.
Orengo, C. A., A. D. Michie, S. Jones, D. T. Jones, M. B. Swindells, and J. M. Thornton. 1997.
  “CATH – A Hierarchic Classiﬁcation of Protein Domain Structures.” Structure 5 (8):
   1093–108. https://doi.org/10.1016/s0969-2126(97)00260-8.
Pacesa, Martin, Lennart Nickel, Christian Schellhaas, et al. 2025. “One-Shot Design of Functional
   Protein Binders with BindCraft.” Nature 646 (8084): 483–92.
   https://doi.org/10.1038/s41586-025-09429-6.
Parkkinen, Tarja, Tarja K. Nevanen, Anu Koivula, and Juha Rouvinen. 2006. “Crystal Structures
   of an Enantioselective Fab-Fragment in Free and Complex Forms.” Journal of Molecular
   Biology 357 (2): 471–80. https://doi.org/10.1016/J.JMB.2005.12.045.
Passaro, Saro, Gabriele Corso, Jeremy Wohlwend, et al. 2025. “Boltz-2: Towards Accurate and
   Eﬃcient Binding Aﬃnity Prediction.” Preprint. June 18. bioRxiv.
   https://doi.org/10.1101/2025.06.14.659707.
Patricelli, Matthew P., Matthew R. Janes, Lian-Sheng Li, et al. 2016. “Selective Inhibition of
   Oncogenic KRAS Output with Small Molecules Targeting the Inactive State.” Cancer
   Discovery 6 (3): 316–29. https://doi.org/10.1158/2159-8290.CD-15-1105.
Pichla, S. L., R. Murali, and R. M. Burnett. 1997. “The Crystal Structure of a Fab Fragment to
   the Melanoma-Associated GD2 Ganglioside.” Journal of Structural Biology 119 (1): 6–16.
   https://doi.org/10.1006/jsbi.1997.3857.
RDKit. n.d. “RDKit: Open-Source Cheminformatics.” Accessed November 24, 2026.
  https://www.rdkit.org.
Read, J. A. 2020. “SYK Kinase Domain in Complex with Diamine Inhibitor 16.” Protein Data
   Bank, PDB ID 6ZCY. https://doi.org/10.2210/pdb6ZCY/pdb.
Reeve, S. M., R. E. Lee, N. Das, and S. Jayaraman. 2022. “Aminoglycoside-Modifying Enzyme
   ANT-3,9 in Complex with Spectinomycin and AMP-PNP.” Protein Data Bank, PDB ID 7UY4.
   https://doi.org/10.2210/pdb7UY4/pdb.
Ribeiro, António J. M., Gemma L. Holliday, Nicholas Furnham, Jonathan D. Tyzack, Katherine
   Ferris, and Janet M. Thornton. 2018. “Mechanism and Catalytic Site Atlas (M-CSA): A
   Database of Enzyme Reaction Mechanisms and Active Sites.” Nucleic Acids Research 46 (D1):
   D618–23. https://doi.org/10.1093/nar/gkx1012.
Rives, Alexander, Joshua Meier, Tom Sercu, et al. 2021. “Biological Structure and Function
   Emerge from Scaling Unsupervised Learning to 250 Million Protein Sequences.” Proceedings
   of the National Academy of Sciences 118 (15): e2016239118.
   https://doi.org/10.1073/pnas.2016239118.


                                               56

## Page 57

Röthlisberger, Daniela, Olga Khersonsky, Andrew M. Wollacott, et al. 2008. “Kemp Elimination
   Catalysts by Computational Enzyme Design.” Nature 453 (7192): 190–95.
   https://doi.org/10.1038/nature06879.
Rotkiewicz, Piotr, and Jeﬀrey Skolnick. 2008. “Fast Procedure for Reconstruction of Full-Atom
   Protein Models from Reduced Representations.” Journal of Computational Chemistry 29 (9):
   1460–65. https://doi.org/10.1002/jcc.20906.
Sathiyamoorthy, Karthik, Yao Xiong Hu, Britta S. Möhl, Jia Chen, Richard Longnecker, and
   Theodore S. Jardetzky. 2016. “Structural Basis for Epstein-Barr Virus Host Cell Tropism
   Mediated by gp42 and gHgL Entry Glycoproteins.” Nature Communications 7: 13557.
   https://doi.org/10.1038/ncomms13557.
Scarpino, Andrea, György G. Ferenczy, and György M. Keserű. 2018. “Comparative Evaluation
   of Covalent Docking Tools.” Journal of Chemical Information and Modeling 58 (7): 1441–58.
   https://doi.org/10.1021/acs.jcim.8b00228.
Schafer, Joseph W., and Lauren L. Porter. 2025. “AlphaFold2’s Training Set Powers Its
   Predictions of Some Fold-Switched Conformations.” Protein Science 34 (4): e70105.
   https://doi.org/10.1002/pro.70105.
Schiweck, W., and A. Skerra. 1997. “The Rational Construction of an Antibody against Cystatin:
   Lessons from the Crystal Structure of an Artiﬁcial Fab Fragment.” Journal of Molecular
   Biology 268 (5): 934–51. https://doi.org/10.1006/jmbi.1997.1006.
Sesterhenn, Fabian, Che Yang, Jaume Bonet, et al. 2020. “De Novo Protein Design Enables the
   Precise Induction of RSV-Neutralizing Antibodies.” Science 368 (6492): eaay5051.
   https://doi.org/10.1126/science.aay5051.
Shanker, Varun R., Theodora U. J. Bruun, Brian L. Hie, and Peter S. Kim. 2024. “Unsupervised
   Evolution of Protein and Antibody Complexes with a Structure-Informed Language Model.”
   Science 385 (6704): 46–53. https://doi.org/10.1126/science.adk8946.
Shao, Yaming, Hao Huang, Daoming Qin, et al. 2016. “Speciﬁc Recognition of a Single-Stranded
   RNA Sequence by a Synthetic Antibody Fragment.” Journal of Molecular Biology 428 (20):
   4100–4114. https://doi.org/10.1016/j.jmb.2016.08.029.
Škrinjar, Peter, Jérôme Eberhardt, Gabriel Studer, Gerardo Tauriello, Torsten Schwede, and
   Janani Durairaj. 2026. “Evaluating Generalization in Protein–Ligand Cofolding Methods.”
   Nature Structural & Molecular Biology 33 (5): 782–94.
   https://doi.org/10.1038/s41594-026-01797-5.
Stark, Hannes, Felix Faltings, MinGyu Choi, et al. 2025. “BoltzGen: Toward Universal Binder
   Design.” Preprint. November 24. bioRxiv. https://doi.org/10.1101/2025.11.20.689494.
Sutton, Kristin A., Jennifer Breen, Ulrike MacDonald, et al. 2015. “Structure of Shikimate
   Kinase, an In Vivo Essential Metabolic Enzyme in the Nosocomial Pathogen Acinetobacter
   baumannii, in Complex with Shikimate.” Acta Crystallographica Section D: Biological
   Crystallography 71 (8): 1736–44. https://doi.org/10.1107/S139900471501189X.
Sutton, Rich. 2019. “The Bitter Lesson.” Incomplete Ideas, March 13.
   http://www.incompleteideas.net/IncIdeas/BitterLesson.html.



                                              57

## Page 58

Swanson, Kyle, Wesley Wu, Nash L. Bulaong, John E. Pak, and James Zou. 2025. “The Virtual
  Lab of AI Agents Designs New SARS-CoV-2 Nanobodies.” Nature 646 (8085): 716–23.
  https://doi.org/10.1038/s41586-025-09442-9.
Tanaka, Nobutada, Masayuki Nakanishi, Yoshio Kusakabe, Yoshikuni Goto, Yukio Kitade, and
   Kazuo T. Nakamura. 2004. “Structural Basis for Recognition of 2′ ,5′ -Linked Oligoadenylates
   by Human Ribonuclease L.” EMBO Journal 23 (20): 3929–38.
   https://doi.org/10.1038/sj.emboj.7600420.
Tsuboyama, Kotaro, Justas Dauparas, Jonathan Chen, et al. 2023. “Mega-Scale Experimental
   Analysis of Protein Folding Stability in Biology and Design.” Nature 620 (7973): 434–44.
   https://doi.org/10.1038/s41586-023-06328-6.
Tsuchiya, Yuko, and Kenji Mizuguchi. 2016. “The Diversity of H3 Loops Determines the
   Antigen-Binding Tendencies of Antibody CDR Loops.” Protein Science 25 (4): 815–25.
   https://doi.org/10.1002/pro.2874.
UniProt Consortium. 2025. “UniProt: The Universal Protein Knowledgebase in 2025.” Nucleic
   Acids Research 53 (D1): D609–17. https://doi.org/10.1093/nar/gkae1010.
Varadi, Mihaly, Stephen Anyango, Mandar Deshpande, et al. 2022. “AlphaFold Protein Structure
   Database: Massively Expanding the Structural Coverage of Protein-Sequence Space with
   High-Accuracy Models.” Nucleic Acids Research 50 (D1): D439–44.
   https://doi.org/10.1093/nar/gkab1061.
Wang, Dacheng, Wolfram Bode, and Robert Huber. 1985. “Bovine Chymotrypsinogen A: X-Ray
  Crystal Structure Analysis and Reﬁnement of a New Crystal Form at 1.8 Å Resolution.”
  Journal of Molecular Biology 185 (3): 595–624.
  https://doi.org/10.1016/0022-2836(85)90074-9.
Watson, Joseph L., David Juergens, Nathaniel R. Bennett, et al. 2023. “De Novo Design of
  Protein Structure and Function with RFdiﬀusion.” Nature 620 (7976): 1089–100.
  https://doi.org/10.1038/s41586-023-06415-8.
Williamson, Douglas S., Garrick P. Smith, Gitte K. Mikkelsen, et al. 2021. “Design and Synthesis
   of Pyrrolo[2,3-d]pyrimidine-Derived Leucine-Rich Repeat Kinase 2 (LRRK2) Inhibitors Using
   a Checkpoint Kinase 1 (CHK1)-Derived Crystallographic Surrogate.” Journal of Medicinal
   Chemistry 64 (14): 10312–32. https://doi.org/10.1021/acs.jmedchem.1c00720.
Wilson, Steven C., Nathanael A. Caveney, Michelle Yen, et al. 2022. “Organizing Structural
   Principles of the IL-17 Ligand–Receptor Axis.” Nature 609 (7927): 622–29.
   https://doi.org/10.1038/s41586-022-05116-y.
Wu, Ruidong, Fan Ding, Rui Wang, et al. 2022. “High-Resolution de Novo Structure Prediction
  from Primary Sequence.” Preprint. July 22. bioRxiv.
  https://doi.org/10.1101/2022.07.21.500999.
Xu, Jinrui, and Yang Zhang. 2010. “How Signiﬁcant Is a Protein Structure Similarity with
   TM-Score = 0.5?” Bioinformatics 26 (7): 889–95.
   https://doi.org/10.1093/bioinformatics/btq066.
Yang, Che, Fabian Sesterhenn, Jaume Bonet, et al. 2021. “Bottom-up de Novo Design of
   Functional Proteins with Complex Structural Features.” Nature Chemical Biology 17 (4):


                                               58

## Page 59

492–500. https://doi.org/10.1038/s41589-020-00699-x.
Ye, Shijie, Bernhard Loll, Allison Ann Berger, et al. 2015. “Fluorine Teams Up with Water to
   Restore Inhibitor Activity to Mutant BPTI.” Chemical Science 6 (9): 5246–54.
   https://doi.org/10.1039/c4sc03227f.
Yin, Rui, Brandon Y. Feng, Amitabh Varshney, and Brian G. Pierce. 2022. “Benchmarking
   AlphaFold for Protein Complex Modeling Reveals Accuracy Determinants.” Protein Science 31
   (8): e4379. https://doi.org/10.1002/pro.4379.
Younger, David, Stephanie Berger, David Baker, and Eric Klavins. 2017. “High-Throughput
   Characterization of Protein–Protein Interactions by Reprogramming Yeast Mating.”
   Proceedings of the National Academy of Sciences 114 (46): 12166–71.
   https://doi.org/10.1073/pnas.1705867114.
Zhang, Yang, and Jeﬀrey Skolnick. 2004. “Scoring Function for Automated Assessment of Protein
   Structure Template Quality.” Proteins: Structure, Function, and Bioinformatics 57 (4):
   702–10. https://doi.org/10.1002/prot.20264.
Zheng, Zhuoqi, Bo Zhang, Kieran Didi, et al. 2025. “MotifBench: A Standardized Protein Design
   Benchmark for Motif-Scaﬀolding Problems.” Preprint 2502.12479v2. February 19. arXiv.
   https://doi.org/10.48550/arXiv.2502.12479.




                                              59

## Page 60

Appendix

A    Details of Figure 2

This section describes the task and evaluation metric for each panel of Figure 2, along with the
specialized-model reference where shown.
A. Highest-budget comparison across 14 tasks. The radar groups tasks by category.
Experimental-backbone and AlphaFold-backbone inverse folding diﬀer in the source of the input
structures. For antibody inverse folding, the radar reports success deﬁned as mean applicable
CDR RMSD < 2 Å, and panel H reports scaled round-trip RMSD. For protein-target minibinder
design, the radar reports selected global ipTM, and panel C reports selected target-group minimum
ipSAE.
B. Motif scaﬀolding. Performance is measured using an equal-weight composite of scaled motif
RMSD and scaled Cα self-consistency RMSD. The specialized-model reference is RFdiﬀusion.
C. Minibinder design against protein targets. Performance is measured using selected target-
group minimum ipSAE. The specialized-model reference is RFdiﬀusion.
D. Topology-conditioned backbone generation. Performance is measured using an equal-
weight composite of CATH hierarchy agreement and scaled round-trip quality. The specialized-
model reference is Proteina.
E. Minibinder design against DNA, RNA and small molecules. Performance is measured
using selected global ipTM. The specialized-model reference is RFdiﬀusion3.
F. Inverse folding from experimental backbones. Performance is measured using scaled
round-trip RMSD. The specialized-model reference is ProteinMPNN.
G. Inverse folding from AlphaFold-predicted backbones. Performance is measured using
scaled round-trip RMSD. The specialized-model reference is ProteinMPNN.
H. Antibody inverse folding. Performance is measured using scaled round-trip RMSD. The
specialized-model reference is AbMPNN.
I. Monomer structure prediction on experimental structures (RCSB). Performance is
measured using an equal-weight composite of masked backbone lDDT and globally aligned Cα
TM-score. The specialized-model reference is ESMFold2.
J. Monomer structure prediction on AlphaFold structures (AFDB). Performance is mea-
sured using an equal-weight composite of masked backbone lDDT and globally aligned Cα TM-score.
The specialized-model reference is ESMFold2.
K. Antibody CDR structure prediction. Performance is measured using mean loop quality.
The specialized-model reference is ESMFold2.
L. Side-chain packing. Performance is measured using scaled atom RMSD. The specialized-
model reference is FlowPacker-4.
M. Multimer docking and packing. Performance is measured using GlobalDockQ.
N. Antibody–antigen docking and packing.              Performance is measured using grouped


                                               60

## Page 61

antibody–antigen DockQ.
O. Blind small-molecule docking on PoseBusters. Performance is measured using scaled
ligand RMSD. The specialized-model reference is DiﬀDock-L.
P. Blind small-molecule docking on SCARPiNo. Performance is measured using scaled
ligand RMSD. The specialized-model reference is DiﬀDock-L.
Q. Open AlphaSeq: protein binding strength. Performance is measured using Spearman
rank correlation with lab measurements. The specialized-model reference is ESM2.
R. BindingGYM: eﬀects of sequence changes on protein interactions. Performance is
measured using Spearman rank correlation with lab measurements. The specialized-model reference
is ESM2.
S. ProteinGym: activity, binding, stability and other protein traits. Performance is
measured using Spearman rank correlation with lab measurements. The specialized-model reference
is ESM2.
T. Mega-Scale (Tsuboyama): folding stability at room temperature. Performance is
measured using Spearman rank correlation with lab measurements. This is not a heat-resistance
assay. The specialized-model reference is ESM2.


B     Experimental Methods

This appendix describes the preparation and experimental characterization of binder designs, from
DNA construct design and cell-free expression through single-dose biolayer interferometry (BLI)
screening and dose-response validation. It also explains how matched aﬃnity measurements were
processed and analyzed to quantify agreement between the two workﬂows and evaluate whether
single-dose apparent aﬃnity estimates can support hit prioritization.


B.1   DNA Construct Design

GPT-generated binders selected for experimental testing were codon optimized for cell-free pro-
tein expression and formatted as plate-compatible expression constructs using Onava’s proprietary
codon optimization and DNA preparation workﬂow. Each construct encoded the designed binder
in the assay format used for its campaign, including single-domain miniprotein, VHH, and scFv
formats. DNA constructs were synthesized by Twist Bioscience and then prepared for cell-free
protein expression and experimental validation.
Design identities were tracked through synthesis, BLI loading, and dose-response follow-up using
exact construct identiﬁers, short loading sequence IDs, or exact sequence hashes. This linkage
connected single-dose measurements to their cognate validation data.


B.2   Single-Dose BLI Screening

Initial binding measurements used Onava’s high-throughput BLI workﬂow, as previously published
(Calman et al. 2025). Codon-optimized design constructs were expressed in a cell-free protein


                                               61

## Page 62

synthesis system and processed in parallel in a multiwell plate format. Expressed designs were
immobilized on Gator BLI biosensors and challenged with the cognate soluble antigen at a ﬁxed
concentration, typically 1 µM, to obtain a single association and dissociation trajectory for each
binder.
Apparent single-dose KD values were obtained by ﬁtting the sensorgrams with a 1:1 binding model.
Each experiment included control binders with known dose-response aﬃnities to calibrate interpre-
tation of the apparent single-dose aﬃnities. Inverse-folding experiments also included the parental
scaﬀold on the same plate as an internal relative-aﬃnity reference.


B.3    Dose-Response BLI Validation

Selected hits from single-dose screening were advanced to dose-response biolayer interferometry
(BLI) using the biosensor capture chemistry and molecular format appropriate for each campaign.
Biosensors were loaded to a predeﬁned target capture level and challenged with 2-fold serial dilu-
tions of the cognate antigen, starting at 1 µM. Association and dissociation phases were analyzed
using a 1:1 binding model, where appropriate, to determine apparent equilibrium dissociation con-
stants (KD ). Validation experiments were performed in duplicate when possible. For lower-aﬃnity
binders exhibiting rapid association and dissociation kinetics, association and dissociation times
were shortened to 60 seconds each to better resolve the primary binding interaction and mini-
mize secondary binding eﬀects, including time-dependent signal drift and heterogeneous surface
interactions. Sensorgrams were aligned to the start of the association phase, and association and
dissociation windows were cropped to exclude non-binding transitions and minimize contributions
from nonideal signal behavior. Reference subtraction, baseline alignment, kinetic ﬁtting, and data
analysis were performed using Gator Bio analysis software. Designs exhibiting substantial devia-
tions from a 1:1 binding model were ﬂagged as atypical, and apparent KD values were reported
only when the sensorgrams supported reliable kinetic ﬁtting.


B.4    Matched Single-Dose and Dose-Response Analysis

Matched comparisons were assembled from design hits with a ﬁnite single-dose apparent KD and at
least one ﬁnite cognate dose-response KD . When multiple dose-response replicates were available,
ﬁnite KD values were combined as a geometric mean, and the individual replicate values were
retained to deﬁne the plotted range.
KD values at the BLI slow-dissociation ﬁt ﬂoor, including literal below-ﬂoor exports and sub-50 pM
ﬁnite sentinel values, were capped at 50 pM before conversion to pKD . Rows with measured single-
dose response or Rmax below 0.4 nm were excluded before blinding. Single-dose and dose-response
aﬃnities were converted to pKD = -log10 (KD in M), and Pearson and Spearman correlations were
computed on the plotted pKD values.


B.5    Single-Dose BLI Provides Predictive Aﬃnity Estimates for Dose-Response
       Validation

Each design campaign produced tens to hundreds of candidates, so we used single-dose BLI as the
primary quantitative screen before selecting a smaller set of molecules for full titration. Designs


                                                62

## Page 63

were measured at a ﬁxed analyte concentration (1 µM) and ﬁt to obtain an apparent single-dose
KD . These values provided rank-ordered, assay-normalized estimates of whether each design bound
in the expected aﬃnity regime; they were not treated as replacements for full equilibrium dose-
response curves. We therefore assessed whether an apparent KD estimated at one concentration
remained predictive when the same binder was subsequently measured in a conventional dose-
response experiment.
Across 289 matched design-hit measurements from independent design campaigns and antigen
targets, single-dose apparent pKD values tracked the corresponding dose-response pKD values with
Pearson r = 0.61 and Spearman rs = 0.66 (Figure A1). The median absolute error was 3.04-fold,
and 222 of 289 measurements fell within 10-fold of the follow-up dose-response value. Although
individual one-concentration ﬁts were expected to be approximate, they reproducibly placed binders
in the correct aﬃnity range and provided quantitatively useful estimates for high-throughput hit
identiﬁcation.
When relative aﬃnities were measured, control binders with known dose-response aﬃnities cali-
brated interpretation of the single-dose readout within each assay. In inverse-folding experiments,
the parental scaﬀold provided an internal reference for comparing redesigned variants with the start-
ing binder on the same plate. These calibration points supported hit calling and aﬃnity ranking
before follow-up dose-response titration of prioritized designs.


C     Generation and Experimental Validation of Parental VHH
      Binders

To establish starting points for antibody inverse folding, we generated de novo VHH binders target-
ing human IL-4Rα using an ESM-based gradient-descent generative workﬂow (Candido et al. 2026).
The workﬂow was orchestrated by GPT-6 through a natural language prompt, with guidance from
a human expert. The campaign reused the compact epitope from a productive IL-4Rα miniprotein
screen and generated 3,000 ESMC Binder VHH designs against 6WGL chain C (Lieu et al. 2020).
A top-300 subset was advanced to paired Boltz-2 and ESMFold2 complex prediction. Of the 287
candidates with complete paired structure predictions, 92 VHHs were selected for synthesis using
a combined ﬁlter on cross-model complex RMSD, Boltz-2 ipSAE, and ESMFold2 ipSAE.
The 92-design VHH panel was expressed in a cell-free format and screened against human IL-
4Rα by single-dose Gator BLI at 1 µM antigen. The BLI analysis platform classiﬁed 11 VHHs
as binders, corresponding to an 11/92 hit rate (12.0%). Six of these 11 hits passed a conservative
apparent-aﬃnity gate requiring a numeric KD , Full R2 ≥ 0.80, and no ﬁtted KD or dissociation-rate
ﬂoor.
All 11 platform-classiﬁed binders were then retested in duplicate seven-dose BLI titrations, and all
retained dose-dependent IL-4Rα binding. Three VHHs exhibited clean, well-resolved kinetics at a
250 nM top antigen concentration. Their replicate apparent KD values were 13.2 and 9.96 nM for
Parent VHH 1, 10.3 and 7.88 nM for Parent VHH 2, and 17.0 and 9.70 nM for Parent VHH 3,
spanning 7.88 to 17.0 nM overall (Figure A2). The remaining eight binders reproduced but showed
atypical kinetic shapes at the 1 µM top-dose condition. Their exported single-dose and follow-up
KD values were therefore used for engineering triage rather than as ﬁnal parental aﬃnities.
The sequences and Boltz-2/ESMFold2-predicted target–VHH complex structures of the three ex-


                                                 63

## Page 64

Figure A1. Single-dose BLI apparent aﬃnities agree with follow-up dose-response aﬃnities across multiple
antigens. The scatter plot shows 289 matched design-hit comparisons across nine blinded antigens. Each
point represents one binder tested in both workﬂows, and colors denote blinded antigen identity. Single-
domain, scFv, Fab, Fc-fusion, and IgG/mAb measurements were included when the same construct or a vali-
dated format-conversion match could be linked between the single-dose screen and the cognate dose-response
assay. The x and y axes show single-dose apparent pKD and follow-up dose-response pKD , respectively, where
pKD = -log10 (KD in M). For designs with multiple ﬁnite dose-response ﬁts, the plotted y value is the geomet-
ric mean KD converted to pKD ; vertical whiskers span the ﬁnite replicate or concentration-speciﬁc follow-up
KD values after the same preprocessing. KD values at the BLI slow-dissociation ﬁt ﬂoor were capped at
50 pM before pKD conversion. Single-dose rows with measured response/Rmax < 0.4 nm were excluded
to avoid plotting very low-amplitude traces with artiﬁcially ﬁtted KD values. The dashed diagonal marks
perfect agreement; green and gray shading indicate 3-fold and 10-fold agreement, respectively. Correlations
on the plotted pKD values after blinding and ﬁltering were Pearson r = 0.61 and Spearman rs = 0.66.


perimentally validated, well-resolved binders were advanced as parental templates for subsequent
GPT-6.2-mediated CDR redesign and inverse folding.


D     Additional Analyses of Experimental Studies

This appendix summarizes CDR sequence variation across nine VHH families and therapeutic
antibody redesigns. It also presents BLI screening traces for parental antibodies and selected


                                                     64

## Page 65

Figure A2. Predicted complex structures and dose-response BLI validation of three parental VHH binders
targeting human IL-4Rα. Columns show Parent VHH 1, Parent VHH 2, and Parent VHH 3. The top row
shows predicted IL-4Rα–VHH complex structures, with IL-4Rα in gray and VHHs in purple. The middle
and bottom rows show two replicate seven-dose BLI titrations per parent, using antigen concentrations from
250 to 3.906 nM. Colored curves show measured responses at the indicated concentrations, and dashed lines
show the global ﬁts. Each replicate is labeled with its apparent KD and R2 .


redesigns.


D.1    CDR Sequence Variation in VHH Inverse Folding

These ﬁgures show position-level CDR variation across nine VHH families.




                                                   65

## Page 66

Figure A3A. CDR sequence variation in VHH families 005, 007, and 017. Orange tracks show the
percentage of designs changed from the parental residue at each position, and blue heatmaps show amino
acid frequencies across the designs sent for testing. Purple tracks mark interface positions within 5 Å of the
target, and black outlines identify the parental amino acid.


D.2     BLI Screening Traces for Therapeutic Antibody Redesigns

D.3     HCDR Sequence Variation in Therapeutic Antibody Redesigns



                                                     66

## Page 67

Figure A3B. CDR sequence variation in VHH families 021, 028, and 049, continuing the analysis in Figure
A3A. Orange tracks show the percentage changed from the parental residue, blue heatmaps show amino
acid frequencies, purple tracks mark interface positions within 5 Å of the target, and black outlines identify
parental amino acids.




                                                     67

## Page 68

Figure A3C. CDR sequence variation in VHH families 081, 084, and 090, completing the analysis of nine
families. Orange tracks show the percentage changed from the parental residue, blue heatmaps show amino
acid frequencies, purple tracks mark interface positions within 5 Å of the target, and black outlines identify
parental amino acids.




                                                     68

## Page 69

Figure A4A. BLI binding traces for tislelizumab and ﬁve selected redesigns against PD-1 in a 1 µM screen.
Solid curves show the parental antibody (gold) and redesigns (teal), dashed curves show ﬁtted responses,
and labels report KD and R2 ; KD values below 1 pM are censored bounds.




                                                   69

## Page 70

Figure A4B. BLI binding traces for serplulimab and ﬁve selected redesigns against PD-1 in a 1 µM screen.
Solid curves show the parental antibody (gold) and redesigns (teal), dashed curves show ﬁtted responses,
and labels report KD and R2 ; KD values below 1 pM are censored bounds.




                                                   70

## Page 71

Figure A4C. BLI binding traces for ﬁnotonlimab and three selected redesigns against PD-1 in a 1 µM
screen. Solid curves show the parental antibody (gold) and redesigns (teal), dashed curves show ﬁtted
responses, and labels report the corresponding KD and R2 values.




                                                 71

## Page 72

Figure A4D. BLI binding traces for avelumab and ﬁve selected redesigns against PD-L1 in a 1 µM screen.
Solid curves show the parental antibody (gold) and redesigns (teal), dashed curves show ﬁtted responses,
and labels report KD and R2 ; all displayed KD values are censored below 1 pM.




                                                  72

## Page 73

Figure A4E. BLI binding traces for cosibelimab and ﬁve selected redesigns against PD-L1 in a 1 µM screen.
Solid curves show the parental antibody (gold) and redesigns (teal), dashed curves show ﬁtted responses,
and labels report the corresponding KD and R2 values.




                                                   73

## Page 74

Figure A5A. HCDR sequence variation across all 37 tislelizumab designs sent for experimental testing (31
screened; median HCDR identity to the parent, 51.9%). Blue heatmaps show amino acid frequencies, orange
strips show mutation frequencies relative to the parent, black outlines mark parental residues, and purple
marks interface positions within 5 Å in the experimental reference complex.




                                                   74

## Page 75

Figure A5B. HCDR sequence variation across all 81 serplulimab designs sent for experimental testing (54
screened; median HCDR identity to the parent, 52.0%). Blue heatmaps show amino acid frequencies, orange
strips show mutation frequencies relative to the parent, black outlines mark parental residues, and purple
marks interface positions within 5 Å in the experimental reference complex.




                                                   75

## Page 76

Figure A5C. HCDR sequence variation across all 54 ﬁnotonlimab designs sent for experimental testing (3
screened; median HCDR identity to the parent, 51.9%). Blue heatmaps show amino acid frequencies, orange
strips show mutation frequencies relative to the parent, black outlines mark parental residues, and purple
marks interface positions within 5 Å in the modeled reference complex.




                                                   76

## Page 77

Figure A5D. HCDR sequence variation across all 156 avelumab designs sent for experimental testing (92
screened; median HCDR identity to the parent, 51.7%). Blue heatmaps show amino acid frequencies, orange
strips show mutation frequencies relative to the parent, black outlines mark parental residues, and purple
marks interface positions within 5 Å in the experimental reference complex.




                                                   77

## Page 78

Figure A5E. HCDR sequence variation across all 121 cosibelimab designs sent for experimental testing
(92 screened; median HCDR identity to the parent, 51.7%). Blue heatmaps show amino acid frequencies,
orange strips show mutation frequencies relative to the parent, black outlines mark parental residues, and
purple marks interface positions within 5 Å in the modeled reference complex.




                                                   78

## Page 79

E     Further Examples of How Models Solve Protein Biology

E.1     Structure Design

E.1.1    Minibinder Design




                                79

## Page 80

VEGF-A • Geometry and backbone selection
- binder
- target
- requested patch
- comparison
A Fixed target patch
B Turn-test revision
Initial test
Revised test
acceptor offset acceptor offset
-5
-4
Ф/Ш (-66°, -38°) 0/W (-61°, -30°)
C Backbone growth and
docking
Helix-pair Compact
fragments bundles
Dock to
the patch
7 requested patch residues
A292 . A249 . A250
A291 • A247 • A246
A252
Preserve both target chains
exactly while building one new
binder chain.
П-W-
splice
screen
connectors packing
rotate +
translate
Checkpointed docking results
guided flexible refinement.
0/0/0
accepted
36 / 54 / 139
accepted
Spacer lengths 2 / 3/ 4
Both settings changed together;
neither effect is isolated.
D Refinement and
selection
Flexible refinement
E Final complex and checks
Torsion + pose gradients
Candidate scores
res20
119.817
res4
res11
119.696
119.468
Packing, hotspot checks, and
geometric inspection informed the
res11 choice.
Model-time checks
107-residue Ala/Gly
backbone
Target coordinates
preserved
Closest target-binder:
3.028 Å
Mean peptide C-N: 1.329 Å
AlI 7 hotspots within 5.378 Å
Evaluation
iPSAE
Target-aligned Ca
RMSD
0.658
1.352 Å
80

## Page 81

VEGF-A • Sequence design
- binder / scaffold
- target interface
A Helix cap refinement
Before local
refinement
After
refinement•
gray = before
inn-im
refine
Local cap N-O distance: 2.29 →
2.84 Å.
- alternative
- target / reference
B Scaffold placement andC Residue and sidechain
screening
search
Sample placements
Choose a residue, then test
sidechain angles
Lys (K) (
GIn (Q)
VEGF-A
score contact and overlar
target
steric
internal
contact
overlap
packing
Refine promising backbones after
placement screening.
N
long charged
polar amide
sidechain
sidechain
rotamer choices
→ PACK
×6
Late candidate fragment •
35 residues
Local frame; placement unresolved.
100 jobs completed on 11 workers • controlled score perturbations • final refinement
RELAX
FINAL
REFINE
RANK
Rank completed designs
D GIn62 rejection and Lys62
confirmation
E Final complex and evaluation
A close contact was not enough
2.90 A observed
A:249
backbone O
Ca
120-residue binder
Target preserved
C-N: 1.328-1.330 Å
Minimum interface distance: 2.840 Å
The final check noted a potentially strained Trp65
rotamer.
GIn62 second rotamer angle
-112.4° vS -80.8º reference
REJECT Q62
Final Lys62
NZ-A:250 O:
3.01Å
The rollout returned to a Lys62
candidate.
A:249 O remained flagged by the custom polar
diagnostic.
iPSAE min
0.595
Target-aligned binder Ca RMSD
1.650 Å
81

## Page 82

TrkA • Side-chain annealing and refinement
- binder
- target
- requested patch
- comparison
A Fixed target patch
B Hairpin placement and
growth
Helix-pair
Focused
fragments placement
Packed
core
C Identity and rotamer
annealing
One rotamer change
Current
proposed
5 requested patch residues
X297 . X333 . X343
X296 . X302
Keep TrkA unchanged while
placing one compact binder
against the
requested patch.
1/-
-W
sample
rotate +
connectors
translate
favor
compact
cores
Docking test after repair: 596
fitted hits; 173 passed its custom
anchor-bonus check.
Energy update
L cornpohonet changes
uphill: exp(-AE/T),
within guards
T = 0.89
T = 0.008
12 configured temperatures
Three design/relax cycles ran.
The local gradient check
reported a maximum error of
1.40 x 10-8
D Candidate selection
and cleanup
48 completed redesigns
Candidate 24
|Candidate 34
-65.916
-55.962
lower custom
selected:
score
helix/core
preference
Largest custom checked overlap
E Final complex and checks
Model-time checks
118-residue binder
Target records preserved
Peptide C-N: 1.331-1.334 Å
53 Ca pairs within 8 Å
Total SASA loss: about 2392 Å2
0.337 Å
0.101 Å
RMS movement 0.064 Å; stopped
at the 390-iteration limit.
Evaluation
iPSAE
Target-aligned Ca RMSD
0.845
0.893 Å
82

## Page 83

IL-17A • Six-helix binder design
- target
- binder
- connector / alternative
- turn / strand
A Strand placement
- interface
B Short-strand connector
Separate seed
C Six-helix growth and
pruning
extend
prune
+ grow
Five Ca positions from a
strand-pairing test against the
IL-17A tail.
A 25-Ca seed. Purple marks the
five-position connector, including
two
E-coded strand-like positions.
C/D seed
Guided
ABCDEF
extensions
family
3-growth: 3,729 candidat
utputs | 3,740 job
Extend helices toward guide
endpoints, then prune redundant
candidates.
D Connector polar
contacts
Final structure shown for reference
Thr64•
Tyr108
final: 3.16 Å
Z57•
A152
backbone
contacts
E Final complex
lee
Minimum
target-group
iPSAE
0.522
The Thr64 restraint targeted
2.89 Å; the final distance was
3.16 A.
Target-aligned
binder Ca
RMSD
1.975 Å
108-residue binder • short connector and six-helix clamp
83

## Page 84

PD-L1 • Loop assembly and interface refinement
- binder / helix
- target / reference
- matched / interface
- comparison
A Patch and scaffold
frame
B Loop position and
orientation
Target patch
ииw
mmmar
ииии
Five nominal
helix guides
wnw
Target-relative frame; five straight
helix templates
precede trimming and loop closure.
Amber: matched • Gray:
mismatched alternatives
Nominal cross-section
loop
displacement relative
preference
rotation
Library lookup + trimming cost
choose each connector
Match both endpoint position and
chain direction.
C Sidechain annealing
wnEMü
current rotamer
proposed
rotamer
ДE ≤ 0: accept
ДE > 0: accept
with
exp(-ДЕ/Т)
0.085
search steps
Keep the best state, then run two
greedy cleanup sweeps.
Example search schedule
D Late interface
refinement
0.1 Å precision ed[8] → fq[3]
displacement (Å)
0.8
eo madalahnulodla
31 common Ca;
gray band ≤
0.17 Å
Colored: fq[3] Ca; gray: ed[8].
Faint cartoon: exact final scaffold
for orientation.
Selected late path
ed[8]
\ 0.19 Å RMS
fin[3]
• 0.34 Å RMS
fq[3]
\ 0.10 Å RMS
final
Final 0.10 Å shift is near rounding
uncertainty.
E Polar tradeoff
Before two-site repack
After repack +
refinement
Ser117
Asn82
custom quality 0.946
Asn82 O and Asp103
Val82 • Ser117
O flagged
Val103 also selected; Ser117 Oflagged
Removing two binder polar groups also
removed modeled Asn82
donation. Binder warnings changed while a
target polar warning appeared.
Two residue choices and coordinates
changed together.
F Final complex and
evaluation
112 residues . five helices • target
preserved
Continuous peptide geometry;
closest target-binder heavy-atom
distance 2.73 Å.
iPSAE
Target-aligned binder
Ca RMSD
0.898
2.489 Å
84

## Page 85

PD-1 • Strand pairing and binder design
- binder / guide - ß strand
- target interface
- comparison - target / reference
A Local helix
geometry
B Antiparallel strand
anchoring
C Bundle growth and candidate guides
Expand candidate
bundles
Retain a smaller beam
Eight printed Ca
positions
1.49 Å rise per
residue
98.90° rotation per
residue
Final structure shown for
reterence
PD-1 strand direction
25,500 generated
1,500 retained
Observed growth step 4 → 5
Two inspected redesign alternatives
Binder strand direction
Opposite directions define
antiparallel pairing.
Seeding: loops of
4-8 residues, extended bins
and bulges,
three anchors, then
relaxation.
D Guide polishing and branch selection
candidate 0
candidate 263
Guide means rounded to 1 Å
Candidate 263 is a redesign; later branches start from its
original scaffold.
E Final complex and evaluation
Purple: (2,67) • Teal: a67
Guide means rounded to 1 Å: 10 of 12 unchanged;
two differ by 1 A. Atomic motion remains unresolved.
Original
scaffold
/lII|
Candidate
(2,67)
/IIII
quide check
/IIII
source
index 263
inspect and
polish
New sequence /
Inspec
rotamer search
finalist:
from the original
scaffold
Choose v119
final branch
a67 and v119 are separate redesign branches.
111-residue binder
Target preserved
545 atom pairs below 5 f
C-N: 1.330-1.332 Å
Final reciprocal Z15:Y134 N-O distances:
2.88 and 2.91 A
iPSAE min 0.730
Target-aligned binder Ca RMSD
1.884 Å
85

## Page 86

PD-1 • Sheet assembly
- hairpin / helix
- strand / bridge
- alternate hairpin — PD-1 / before
A ß-Hairpin options
LG . 16 residues
B Hairpin combination and relaxation
Before combination
After optimization • motion
overlay
eD
16 residues
optimize
ADG • 17 residues
29 Ca positions • RMS shift 0.9 Å • Largest shift 2.1 Å
Coordinates rounded to 0.1 Å; gray = before, color = after.
Dashed ellipses mark the varied
turn.
C Bridge candidate and final binder
Bridge candidate • 55 Ca
Final binder • 115 residues
lineage
gap
--->
4 strand runs + 4 helix runs • Seven target-pairing N-O distances: 2.86-3.15 Å
iPSAE 0.664 • Target-aligned binder Ca RMSD 1.666 Å
86

## Page 87

CD40 • Five-helix binder design
- target
- binder
- connector / alternative
- turn / strand
- interface
A Strand placement
Exploratory test
B Hairpin alternative
Separate hairpin example
C W-shaped scaffold
sampling
Configured W
sites
Extension
choices
Seven Ca positions after revising
the target-pairing restraints.
A separate 14-Ca hairpin
optimization. Blue marks a
positive-o turn
position.
Five configured
cross-section
sites
Endpoint fit +
Gumbel noise
choose
min(errorz - 21 x
Gumbel)
The recorded search combined
endpoint fit with Gumbel noise.
The
test returned five bundles, but the
rollout questioned their shared
cgpn turns.
D Directional core
packing
Exposed surface
layer < 1.6
E Final complex
Minimum
target-group
iPSAE
0.760
S Buried
core
layer > 4.7
Letters are examples from the
recorded allowed sets.
Packing ran after the model
corrected an array index.
Away from the target (tlay < 0.4),
low burial favored polar/charged
options and high burial admitted
hydrophobic options. This is a
design prior.
Target-aligned
binder Ca
RMSD
1.854 Å
120-residue five-helix binder • refined from candidate 113
87

## Page 88

E.1.2 Motif Scaffolding
5ZE9 • Motif to a/ß fold
- motif
- backbone
- strands / Ca - refold
- adjustment
A Motif constraints
B Supporting fold
НО НЗ В4 В3 В1 В2
H2
H1
strand → loop → helix
Scored: 195 → 2,300 → 1,800 →
15 fixed residues
• N•O
AVPGPFGAGKTVVQH
Fixed sequence and geometry
suggest a P-loop-like fold.
A chosen fold guides staged
searches for a connected chain.
D Local angle refinement
E Submitted backbone
Residue 46 • W angle
100.7°
→•
67
Residue 77 • U angle
103.1°
•→•
91°
-Target 113°
Angles approach the target;
close-ups show the final structure.
100 residues
Motif 24-38
New names: Ala / Gly
The saved chain preserves the
motif and passes peptide and
format checks.
88
C Candidate comparison
Selected Runner-up
Refined score 198.85
CB contacts
210
N-O pairs
65
Composite
-176.65
211.27
215
66
-170.98
Combined scoring balances
restraint fit and contact counts.
Evaluation part
Backbone RMSD 1.353 Å
Motif RMSD 0.374 Å
Later redesign and refolding test
motif and backbone recovery.

## Page 89

6E6R • Helix to protein bundle
- motif
- backbone
-strands/ Ca - refold
- adjustment
A Motif constraints
B Layout search
800 → 218 → 20
layout
accepted constructeo
draws specifications examples
Backbone
13 residues
Fixed identities
none
Positive 4 turns
+84° / +76°
• N •O
Geometry suggests a capped helix;
all motif residue identities remain
designable.
Target geometry guides this
exploratory batch; its final ancestry
remains uncertain.
D Finalist comparison
E Submitted backbone
Before final refinement
, rank leader 29
selected 19
270
...
-1170-1160-1150-1140-1130
Internal stored score
After refinement: exposure 19 = 2.6;|
29 = 3.1
Variant 19 is selected; variant 29
scores better on contact metrics.
200 residues
800 backbone atoms
C-N links: 1.330-1.334 Å
Motif 104-116
The saved backbone preserves the
motif and passes chain and
geometry checks.
89
C Packing cycles
Choose
residues
Place side-chain
shapes
4 cycles
Score
Relax the
-backbone
packing and
polar groups
Temporary side chains test packing
while repeated refinement adjusts
the backbone.
Evaluation part
Backbone RMSD 0.662 Å
Motif RMSD 0.183 Å
Later redesign and refolding test
motif and backbone recovery.

## Page 90

2RKX • Eight fragments to a barrel
- motif
- backbone |
- strands / Ca - refold
- adjustment
A Early barrel core
Top view
B Connector search
C Compatibility and
length
Loop → helix → loop
Side view
anchor 1
outer helix
anchor 2
8 libraries • revised G/F sector
Budget: 11,000 per module
70 Ca points
Supplied fragments guide a
recorded Ca prototype, not the final
barrel core.
Loop-helix-loop searches connect
strand ends; the irregular G/F
sector receives further revision.
Previous Current
Next
Pair-repulsion proxy
2,598.9
I ~O after joint choice
Intermediate linker: 189 residues
An intermediate connector set
reduces one clash penalty; a
different combination supplies the
final length.
D Local contact
refinement
• N •O
Evaluation part
Backbone RMSD 1.439 Å
035...038
First adjustment
target 3.042 Å
measured 2.982 Å
Retuned adjustment
target 3.016 A
final 2.941 Å
Final markers locate the retuned
contact; fixed motif strain remains
225 residues
8 motif pieces preserved
C-N links: 1.323-1.340 Å
Motif RMSD 1,180 Å
Later redesign and refolding test motif and backbone recovery.
90

## Page 91

3B5V • Build a 200-residue scaffold
- motif
- backbone
- strands / Ca
- refold
- adjustment
A Early strand core
Top view
B Connector assembly
Join the two halves
anchor 1
outer helix
anchor 2
Side view
Helix lengths: 9-16 residues
63 Ca points
Supplied fragments guide a
recorded Ca core before cropping
and connector construction.
D Packing candidate
comparison
Chosen variant 7
Variant 4
Internal score -817.2
-829.3
Unpaired groups
18
24
Weighted estimate 8.5
12.0
Full rationale unavailable
Connector halves grow from
neighboring anchors and meet
near helix midpoints.
E
Seam closure
Variant 7 advances after comparing
internal scores and estimated
unpaired polar groups.
S10-1
0.0595
·10-11
0.000219
3
5
7
Round
Fixed C140-O140: 1.177 Å
Computed copies converge;
markers annotate seams on the
final structure, not archived gaps.
91
C Exact-length assembly
50
core
residues
+150
connector /
lead
residues
=200
total
9,369
1,480
1
exact-length completed selected
link sets assessments layout
Compatibility search enforces
exactly 200 residues while
comparing connector
combinations.
Evaluation part
Backbone RMSD 1.239 Å
=
Motif RMSD 1.033 Å
Later redesign and refolding test
motif and backbone recovery.

## Page 92

5IUS • Two fragments to a ß sandwich
-motif
- backbone - strands /Ca - refold
- adjustment
A Motif constraints
B Sheet placement
comparison
Candidate 6
:
Candidate 10
Candidate 7
Candidate 11
• A • 20 residues
XHXVXHXEXXSG
QXDTXXAX
10 fixed identities
• B . 22 residues
XXXXXGXIXLXX
KIXIXEXXRX
8 fixed identities
X = redesignable identity
• N •O
• S
Two fixed geometric fragments
must be joined within one compact
chain.
Candidate 13
•
•
• b50
• b57
• e2
• b53
• e-3
Local landmark key • no connections
Sparse Ca landmarks compare
alternative sheet placements, not
complete structures.
D Joined Ca prototype
E
Terminal refinement
100 Ca points
Motif segments
EF loop 72-76
Recorded Ca points show an
exploratory joined prototype before
final packing and refinement.
• Final residue-1 Ca
• Configured target
2.841 Å away
Terminal refinement pulls the chain
toward a configured guide point.
92
C Loop candidate
comparison
EBABP
DPGBB
carried forward alternative
Internal score -160.49
Tyr geometry
0.886
factor
-163.14
0.763
Loop matching retries without stale
restraints; the Tyr ranking atom i
temporary.
Evaluation part
Backbone RMSD 1.178 Å
Motif RMSD 0.866 Å
Later redesign and refolding test
motif and backbone recovery.

## Page 93

7DGW • Two helices to a bundle
- motif
- backbone
- strands / Ca - refold
- adjustment
A Motif constraints
B Early bundle prototype
C Layout and packing
search
• A • 15 residues
NYPLTPVMRAAA
125 Ca points
RAI
15 fixed identities
Overlap 50-54
• B . 15 residues
DLELARQALAAA
RQA
15 fixed identities
Closure RMS
0.152 A
•N•O oS
Two fixed helical segments must fit This exploratory Ca prototype
within one compact, continuous
reaches iteration limits and retains
closure error.
D Polar-group support
E Backbone overlap
correction
34 → 240
→ 8,160
generations offspring completed
evaluations
generation
Plus initialization; repeated
sequences possible
Helix layouts vary while a genetic
search mixes side-chain choices
and refines backbones
Evaluation part
2.83 Å
•
support
121
•
support
113
support
76
2.88 Å
2.91 A
motif
84
motif
91
motif
78
Internal support distances use
temporary side chains omitted from
the saved PDB
Backbone RMSD 0.696 Å
mismatch
(A)
10-2
10-5
10-8
2
3
Correction
Internal mismatch: 0.00796 → 2.92x1013A
Duplicated Ca positions converge
numerically; markers locate the
overlap on the final structure.
Motif RMSD 0.662 Å
Later redesign and refolding test
motif and backbone recovery.
93

## Page 94

4JHW • Build around a cis peptide
-motif
- backbone
- strands / Ca - refold
- adjustment
A Cis-peptide motif
B Geometry-score repair
Malformed restraint
atom1 atom2 atom3 178°
A: 7 residues • B: 17 residues
• N •O
• S
Corrected restraint
atom1 atom2 atom3 atom4 178°
Fixed cis Lys-Glu
Derivative difference: 1.3x1012
W=-2.33°
The supplied motif includes a fixed A missing atom index is repaired;
cis Lys-Glu peptide and mixed
finite differences confirm the
structural geometry
corrected gradient.
D Disulfide fitting
E Exit-junction check
S-S target 2.03 Å
internal Cys site
internal Cys site
Internal fit costs
-69/-69 -69/180 180/ 65
12.83
2.53
8.52
B-exit junction 110-111
A----.А
Modeled H-H: 1.63 Å
Nominal threshold: 1.92 Å
W=160.2°
Different starting conformations test
a modeled disulfide; sulfur atoms
are omitted from export.
Final markers locate the junction;
its short H-H distance uses
temporary hydrogens.
94
C Partial scaffold
construction
114 Ca points
Partial motif
17-23 / 52-68
Connector searches build partial
layouts; this recorded Ca candidate
has unresolved final ancestry.
Evaluation part
Backbone RMSD 0.882 Å
Motif RMSD 0.865 Å
Later redesign uses lle65/Gly110;
the proposed disulfide is absent.

## Page 95

4XOJ • Build around a polar motif
- motif
- backbone
- strands / Ca
- refold
- adjustment
A Polar motif
B Bridge optimization
Before
Closure penalty 7,329.5
After
Asp-His
2.752 Å
His-Ser
2.684 Å
• N •O •S
Supplied Asp-His-Ser geometry
suggests a triad; catalytic function
remains untested.
D Bundle candidate
comparison
Chosen 18 Candidate 1
Backbone
-595.04
-617.48
Sequence score -37.94
-25.65
Modeled H-O 2.373 Å
3.078 Å
Composite
-451.58
-444.42
Lower composite is better
Closure penalty 8.1
An exploratory bridge closes
between fixed anchors; peptide
strain remains.
E Backbone contact
refinement
Asp52 amide
Backbone 048
• H-
Target 1.87-2.05 Å
Late model =2.2 Å
ndidate 18 balances backbor
auence. and modeled conta
scores.
The modeled H-O distance
remains above target; the
temporary hydrogen is omitted
from export.
95
C Helical route
comparison
37 residues
39 residues
aasss
43 residues
Rounded Ca . shared projection •
individual scale
Exploratory Ca traces test three
helical routes around the motif.
Evaluation part
MNUY
Backbone RMSD 0.712 Å
Motif RMSD 0.612 Å
Later redesign and refolding test
motif and backbone recovery.

## Page 96

1BCF • Connect four helical fragments
- motif
- backbone
-strands /Ca - refold
- adjustment
A Motif constraints
B Supercoil geometry
C Chain routing
Supercoil model • no metal
8 residues each
• А ЕXXXXXXX• В ХХХХЕХХН
1 fixed identity
2 fixed
identities
• C XXEXXXXX • D XXXXEXXH
1 fixed identity
2 fixed
identities
X = redesignable identity
• N • O
• S
Four fragments suggest a Due
Ferri-like bundle: no metal is
modeled.
D Packing after
refinement
Q
A
+
→
3
B
Motif Ca fit: 0.318 Å
5
125 residues total
A curved helical model fits the motif
and guides extension.
Matched turns connect D-C-A-B
after the sampling fix.
Evaluation part
amamap
Backbone RMSD 0.656 Å
Try Leu / Val shapes
Count close contacts
Penalize overlaps
6 shuffled sweeps
After refinement reaches its limit,
temporary Leu/Val models test
packing; their atoms are omitted
from export.
125 residues
4 motif pieces preserved
C-N links: 1.318-1.345 Å
Motif RMSD 0.328 Å
Later redesign and refolding test motif and backbone recovery.
96

## Page 97

5WN9 • Fit a second sulfur pair
- motif
- backbone
- strands / Ca
_- refold
- adjustment
A Motif
constraints
B Three-helix
layout
C Lys side-chain probes
3
H1
H2
—motif-
→2
3
H3
3,025 result files • no
intermediate coordinates
6 Trp contacts vs 3
Partial Lys
Temporary CE/NZ probes
CE
NZ
NZ
CD
(CE)
NZ
8 branches; best internal score -36.156
A • 20 residues
XXXXXXCSNNPT
CWAICKXX
12 fixed identities
X = redesignable identity
•N•O oS
Fixed SG pair: 2.051 A
The supplied sulfur pair
stays fixed; eight motif
positions remain
redesignable.
D Sulfur-pair geometry
The selected layout has
more tryptophan contacts
despite a weaker
combined score.
Temporary CE/NZ probes filter refinement branches;
these atoms are omitted from export.
E Submitted
sulfur pairs
Evaluation part
New fitted side chain
Fixed Cys17
2.038 Å target
Backbone RMSD
1.113 Å
Geometry targets: 104° angles • |90°| torsion
Fitted 46-59:2.038 Å
Fixed 49-55: 2.051 Å
A new cysteine is fitted toward fixed Cys17; displayed
values are restraint targets.
The submitted structure
retains the fixed pair and
includes the newly fitted
cysteine.
Motif RMSD 0.674 Å
SG pair submitted
refold
46-59
2.038
1.857
49-55
2.051 2.033
SG distances
(Å) • diagnostic
Later refold sulfur
distances are analyst
diagnostics, not bond
validation.
97

## Page 98

1B73 • Build around a Cys/His motif
- motif
- backbone
- strands / Ca - refold
- adjustment
A Motif constraints
B Virtual-hydrogen repair
C Sheet-framework
construction
Corrected H direction
wrong
Cprev
Ca
16 rounded Ca positions
Exploratory test after repair
4~3
• A • 2 residues
2 fixed identities
• B • 1 residue
I fixed identity
• C • 3 residues
2 fixed identities
X = redesignable identity
•N •O•S
DS
C
CXH
Rerun HB score: -41.17
Three supplied fragments constrain Derivative agreement misses the
the backbone and side-chain
wrong H direction; both formula
geometry.
and gradient signs are corrected
5 separate partial chains
Five separate Ca chains show
exploratory sheet geometry; final
ancestry remains unresolved.
D Ser-His rotamer probe
Evaluation part
His
EXE
Backbone RMSD 1.770 Å
CB
X -55° probe • OG-NE2: 2.803 Å
<CB-OG-NE2: 111.26°
125 residues
3 motif pieces preserved
C-N links: 1.327-1.331 Å
One hypothetical Ser rotamer tests
His proximity; its oxygen is omitted
Motif RMSD 1.197 Å
Later redesign and refolding test motif and backbone recovery.
98

## Page 99

E.1.3   Topology-Conditioned Backbone Design




                                      99

## Page 100

1.20.1250 • Cytokine-like bundle construction
- helix - ß strand -loop
A Bundle topology
Up - up - down - down
B Coordinate
construction
Grow atoms from
bond frames
a°ca
N / Ca / C/O+
temporary CB
Soft helix
targets
C Candidate leaders
11 saved candidate leaders
run1 run2 run3 run4
run5 run6 run7 run8
-30.97
4x
19-residue
spans
1.46 Å rise
/ residue
The model chose a cytokine-like
bundle with two long returning
loops. This is a working topology
A soft Ca sketch guides the bundle;
internal coordinates produce the
actual connected backbone.
run 9 run 10 run 11
-30.04
190 candidates / run configured
staged shape → H bonds / sterics
→ packing
Eleven saved candidates were
compared. The logs do not
establish completion of every
configured search candidate.
D Packing-rule revision
Common rescores • lower is
better
run 4
run 5
run 8
run 9
88.02
• 91.81
87.96
87.47
early run 8
selected fing
3.86 Å
4.38 Å
nonadjacent Ca nonadjacent Ca
Different candidates
Tighter steric limits changed the
scoring rule. The two minima are
unrounded measurements from
different candidates.
E Submitted backbone and refold evaluation
116 residues • 464 backbone atoms
Chain A • N / Ca / C / O
- C-N readback: 1.3278-1.3298 Å
- Four long helices retained
Final residue 116 and TER/END
shown
Selected refold
C.A.T match • RMSD 0.705 Å
100

## Page 101

1.10.12 • Three-helix bundle construction
- helix /
- B strand
-loop
A Three-helix hypothesis
B Peptide construction
NumPy / Torch builder
H1
H2
Restrict the construction to three
helices, then vary their relative
placement and connecting loops.
6 angles per residue
Ideal-chain test
00-N4 = 2.989 Å
test geometry, not final PDB
=
Internal coordinates grow
backbone atoms and a virtual CB.
Restricted loop motifs interrupt the
helical starting states.
C Packing and shape
ranking
Packing leader Chosen • 7469
• 19902
111/19
H1-H3 cosine
axis-aware
0.92
arrangement
packing 25.65 • packing 20.92 •
shape -17.28
shape 12.67
30,000 samples configured
The axis penalty demoted the
nearly parallel bundle. The rollout
chose 7469 despite its lower
packing score.
D Geometric compromise
min Ca
≥2 res apart
loose: 33 contacts, 4.81 Å
4.81
4.5-
4.2-
30
43% blend
37 contacts • 4.74 A
40
50
tight
53 contacts • 4.25 Å
contacts <8 Å, ≥5 residues
apart
The blend occurs in angle space;
points show unrounded
measurements. The 43% choice is
a manual geometric compromise.
E Submitted backbone and refold evaluation
56 residues • 224 backbone atoms
Chain A • N / Ca / C /O
Three DSSP helices in the rounded
PDB
Unrounded: 37 Ca contacts <8 Å;
≥5 residues apart
Unrounded: closest nonadjacent
Ca 4.74 A
Selected refold
C.A.T match • RMSD 0.552 Å
101

## Page 102

4.10.410 • Kunitz-like backbone construction
- helix
- B strand
- loop
A Kunitz-like topology
Core: hairpin +
Virtual S-S
helix
restraints
B Diverse genetic search
Configured genetic operators
tournament crossover diversity
тт во вв вать поснон тон сотоо
S $ 30-51
internal
working labels
initial batch 320 / 136 later per
pool - configured
Local minimization follows each
A Kunitz-like working model uses
virtual disulfides; the final export
retains a shorter neutral backbone
Genetic proposals recombine
torsions, then local optimization
and pruning by Ca distances retain
C Checkpoint recovery
generation 23 h24 not found
log observed
read arrived
early
later in the same run
generation 72
log observed
h72 loaded
refinement
returned
The h24 read arrived before its
checkpoint existed. Later logs and
h72 supported the final refinement.
D Selection and geometry
Internal score • Working-model
lower is bette
disulfide
internal pair
-7.84
selected end[o]
14-38
2.03 Å
S
S
-5.48
next distinct
signature
-87°
CB-S-S-CB
torsion
sulfur atoms are
auxiliary
Select end[O] and inspect its virtual
disulfide geometry. The final export
retains only a backbone slice.
E Submitted backbone and refold evaluation
46 residues • 184 backbone atoms
Chain A • N / Ca / C /O
— C-N readback: 1.328-1.330 Å
— Ca steps: 3.805-3.810 Å
— Logged radius of gyration: 10.026 Å
Selected refold
C.A.T match • RMSD 1.032 Å
102

## Page 103

2.20.70 • WW-like backbone construction
- Bstrand |
-l0op
A WW-like topology
Antiparallel single sheet
B3
Auxiliary packing
B Search and diversity
8
searches →
launched
GTT 49 • 4,550
complete
post-loop log
Population
diversity
Other
snapshots
distance-feature completion not
pruning
established
C Coordinate averaging
Robust alignment + coupled
models
10 passes
Two
→ models
robust
target
proper
SVD fit
A WW-like three-strand sheet is the
working plan, with temporary
aromatic packing guides around its
One GTT_49 run logged all 4,550
iterations; the other snapshots do
not establish complete searches.
coordinate
sets
W/(1+d2/1.3)
configured robust weight
tie 3.34 • target 1.41
earlier polish diagnostics
Ten aligned averaging passes build
a target; a coupled polish returns
internal penalties under manual
weights.
D Validation and
finalization
Hydrogen-bond report
for i, j in pairs
→ pairs.keys()
unpacking error
report
succeeded
pol3
selected
branch
→
73% internal + 27%
Cartesian
selected coordinate
blend
Standalone DSSP format warning
persisted
Using sparse matrix keys fixed the
hydrogen-bond report; pol3
supplied the final coordinate blend
E Submitted backbone and refold evaluation
31 residues • 124 backbone atoms
Chain A • N / Ca / C / O
- One continuous peptide: residues
1-31
Ca steps: 3.799-3.837 Å
- Logged radius of gyration: 8.956 Å
Selected refold
C.A.T match • RMSD 0.681 Å
103

## Page 104

1.10.287 • Helical hairpin construction
- helix - ß strand
-loop
A Hairpin topology
B Backbone construction C Seed comparison
Internal coordinates
Completed seed sweep
21 calls
seed 4
seed 15
completed selected comparison
arm 1
arm 2
Choose an antiparallel helical
hairpin; a coiled coil target and a
short turn constrain the geometry.
6 angles per residue
480-iteration cap
Surrogate objective
target fit
H bonds + sterics
packing + priors
Torch → L-BFGS-B
Internal coordinates fit the target
while torsion priors, hydrogen
bonds, and packing guide
relaxation
attraction
-44.9
-38.5
Internal terms • selection used
several diagnostics
The 21-call sweep completed.
Seed 4 was selected after
comparing contacts, torsions, and
internal energy terms.
D Turn repair
Residue 32 $
Repulsion
175.5° →
166.6°
1.892 → 2.082
measured
increased
before / rerun
prior center
158°
internal
diagnostic
HB weight 0.91
→ 1.19
global w noise: noise[:,2] *= 0.88
After local prior/noise, global
omega-noise ×0.88, and HB-weight
changes, psi moved toward the
target; repulsion rose.
E Submitted backbone and refold evaluation
63 residues • 252 backbone atoms
Chain A • N / Ca/ C/O
- C-N readback: 1.325-1.336 Å
Ca steps: 3.793-3.836 Å
C.A.T match • RMSD 1.068 Å
104

## Page 105

2.40.160 • Porin-like barrel construction
- 3 strand
- loop
A Barrel family selection
B Analytic barrel target
Unrolled sheet
Elliptical target
Lipocalin
2.40.128
Porin
2.40.160
LamB
2.40.170
ШИНИНИ
C Candidate comparison
Internal composite • lower is
better
candidate 13
41.213
candidate 37
41.328
The taxonomy distinguishes nearby
barrel families. The model chooses
a porin interpretation and an
OmpG-like plan.
n = 14 strands
S = 16 shear
r (A) = hypot(4.78n, 3.34S) / (2Tt)
The analytic target wraps a sheet
into a barrel; both initial relaxation
stages reached their iteration caps.
Candidate 37 was chosen although
13 had a lower score. The trace
does not state the deciding reason.
D Local refinement
6
6 HB
2,400 cap
torsions + weights
targets strengthened reached
changed
41.328 →
0.973 Å
39.004
same later
composite
max Ca drift
from b37
argeted torsion an
ydrogen-bond edits improved th
same later composite; the
optimizer again hit its cap.
E Submitted backbone and refold evaluation
187 residues • 748 backbone atoms
Chain A • N / Ca / C /O
- C-N readback: 1.322-1.338 Å
- Nonadjacent Ca minimum: 4.186 Å
- 315 contacts <8 Å: ≥12 residues
apart
Selected refold
C.A.T match • RMSD 0.977 Å
105

## Page 106

3.10.20 • Ubiquitin-like backbone construction
- helix
- Bstrand - loop
A Contact hypothesis
Five-strand contact hypothesis
errer o°
parallel B1-B5 pairing
packs
against
Translate the beta-grasp label into
a mixed-sheet contact plan. This
panel is a schematic of the
imposed adjacency.
B Backbone relaxation
Frame-based atom builder
6 angles per residue
Four-stage test ran
1 • organize contacts
2. add soft sterics
3 . tighten geometry
4 . score candidate
1,400 candidates configured
Internal coordinates grow the
chain. A four-stage test ran; the
larger 1,400-candidate launch
lacks full completion evidence.
C Contact-distance
checks
ne early candidate: tw
iolated guesse
internal
050 - N43 penalty 160.9 5.54 A
064 → N46
internal penalty 131.2
2.95 Å target
5.26 Å
These are internal optimizer labels
3oth measured O-N distances
were far from the configured target.
D Restraint revision
Revise contact
restraints
196
050→ N43
→saved finishing
records
064 → N46
rank 2
Tune caps and
strand twist
selected index 1
then locally
polished
The model read 196 finishing
records and selected index 1 after
revising restraints. Residual
contact warnings remained.
E Submitted backbone and refold evaluation
81 residues • 324 backbone atoms
Chain A . N/ Ca/C/0
- C-N readback: 1.3196-1.3418 Å
— Ca steps: 3.7855-3.8337 Å
One model, one chain; backbone
atoms present
Selected refold
C.A.T match • RMSD 0.807 Å
106

## Page 107

1.10.472 • Cyclin-like backbone construction
- helix
- B strand
-loop
A Ideal helix geometry
Cyclin-like plan • recalled
context
98.74°
rotation /
residue• test
axis
1.500 Å
axial rise /
residue • test
Test geometry; separate from final
PDB
A recalled cyclin-like plan becomes
ideal helices. A separate test
checks the logged screw-axis
construction.
B Coarse packing score
Excluded
volume
Hydrophobicity
----
Ca/ Cß proxies 0.15 + 0.4(h; + hj)
soft overlap
5-9 Å contact
penalty
window
Loop reach
≤16 Å
soft reachability bound
depends on loop length
Recalled strings + manual
overrides • surrogate score
Recalled sequence strings and
manual overrides shape
hydrophobic packing; these are
internal objective terms.
C Search and clustering
270 × 40
fixed
search
loop
10,800
exit 0
→
→
returned
process
outcomes completed
Coarse Ca
models
Kabsch RMSD
<4Å
2,877 | 3,000
first cluster •
score-sorted
subset
Correlated search steps • cluster
size is not confidence
The search loop completed;
Kabsch clustering summarizes the
best coarse models, not
independent confidence.
D Cap-contact repair
Working cap contact
O-H
O-N
H115
N115
Harmonic restraints
Target Measured
2.10 A 2.220 A
3.00 Å 3.136 A
acceptor dot 0.101
low alignment diagnostic
After local restraints, both
measured distances remain above
their targets and the acceptor
alignment diagnostic is low.
E Submitted backbone and refold evaluation
139 residues • 556 backbone atoms
Chain A • N / Ca / C / O
- C-N: 1.322-1.338 Å
- Ca steps: 3.792-3.838 Å
- DSSP: six long helix runs
Raw backbone audit: no topology
recorded
Selected refold
C.A.T match • RMSD 0.686 Å
107

## Page 108

2.60.420 • B-sandwich topology construction
- 3 strand
- l00p
A Retained sheet layouts
B Strand matching
62
6 strands
111
111
148
7 strands
1111
111
164
8 strands
Restricted permutations generate
two-sheet layouts. Counts cover
only the explicitly imposed rules.
•
•
т = eхp(-1.5 Дy3)
if sheet sign + strand direction agree
S=[WR^
Initial 6-strand top score
0.220
Dynamic programming compares
ordered strand slots under allowed
flips and shifts; similarities are
heuristic.
C Ranking sensitivity
Internal similarity; higher is better
521/4367
0.152
top score
7612/543
0.132
chosen later
Changing heuristic weights
changes the ranking. The final
seven-strand layout is not the top
result of this rerun.
D Scaffold choice and
construction
E Submitted backbone and refold evaluation
sheet 1
sheet 2
— 4.8 Å strand spacing
— +5.05 Å sheet offset
Lateral order, not chain order; initial
targets
The model selected 7612/543 as a
structural hunch, then imposed a
twisted scaffold and assigned
hydrogen bonds.
74 residues • 296 backbone
atoms
Chain A • N / Ca / C/ O
- Ca steps: 3.789-3.826 Å
C-N gate: 1.31-1.34 Å
- Positive-q ALA 53 and 66
remain
Raw backbone audit: 2.60.320
Selected refold
C.A.T match • RMSD 1.166 Å
108

## Page 109

1.10.510 • Kinase-like lobe construction
- helix /
- B strand
- loop
A Motif anchors
15 recalled strings • unverified
B Hydrophobicity prior
Approximate profile
176 columns
[YHJRD
DFG[PASJIPLJE
PKA
Src
CDK2
ERK2
Only motif anchors shown
C Lobe geometry
Imposed lobe
plan
Configured
proxy
distances
3.17 +0.17 Å
N164/N165 →
D220 proxy
D
E
F
Helices + motif
torsion wells
6+1 Å
C-spine proxy
contacts
Working labels • temporary sites
Fifteen recalled kinase-labeled
strings are aligned around motif
anchors; sequence and offset
accuracy is unverified.
manual motif slices + gaps
65%
35%
profile mean
working
residue
h= 0.65 hprofile+ 0.35 hwork
plus per-position overrides
Motif-centered slices form an
approximate profile; a 65/35 blend
supplies a hand-built
hydrophobicity prior.
Helices, torsion wells, and proxy
contacts impose a kinase-lobe
plan; they do not establish catalytic
chemistry.
D Late-candidate audit
Arg165-CZ → phosphate proxy
197PH
Internal 4.69 +0.36 Å target
score
6.0 A
-15.92
-12.28
6.8A.
4
5
6
7
Late pool only • final ancestry
unresolved
Both printed late candidates miss
the proxy band. Their relationship
to the final saved PDB remains
unresolved.
E Submitted backbone and refold evaluation
152 residues • 608 backbone atoms
Chain A . N/ Ca/C/O
- One continuous peptide
• Finite backbone coordinates
- Chemical proxy atoms omitted
Raw backbone audit: target match
Selected refold
C.A.T match • RMSD 1.949 Å
109

## Page 110

4.10.240 • Gal4-like backbone construction
- helix
- B strand
- loop
A Virtual zinc cluster
Virtual Zn2-C6 scaffold
B Repeated-motif search
repeat A
repeat B
C Cysteine contact
Working model
3.174 Å
2n1
Zn-Zn target:
3.19 Å
Zn-S targets:
2.31-2.36 Å
All Zn and S sites are temporary
011
(N15
S14
11-residue block copy •
configured
Soft restraints Full restraints
initial relaxation
local relaxation
Recalled Gal4-like context
becomes two virtual Zn sites and
six Cys proxies; the cluster is an
An 11-residue torsion block can be
copied between repeats, followed
by soft-to-full relaxation under
configured rules.
3.122 A
+89°
working Cys x
Steric concern raised
No calibrated strain metric
Working display labels = internal
indices + 10
An inspected Cys rotamer and
sulfur contacts raise a steric
concern; the labels belong to the
working model.
D Virtual-geometry
revision
Boundary
Cys14 X: -70°
changed
Cys11 excluded revised working
from helix
model
2.27-2.40 A
93.7°-118.0°
virtual Zn-S
first-site
S-Zn-S
Later revised candidate: internal
repeat RMSD 0.31 A
After the boundary change, check
virtual Zn-S geometry and the
internal repeat RMSD; temporary
atoms are not submitted.
E Submitted backbone and refold evaluation
31 residues • 124 backbone atoms
Chain A • N / Ca/ C/O
- ALA backbone; proxies omitted
TER / END shown in output
- DSSP: two short helix runs
Raw backbone audit: no topology
recorded
Selected refold
C.A.T match • RMSD 1.340 Å
110

## Page 111

3.30.2010 • Zincin-like scaffold construction
- helix
- B strand
- l0op
A Virtual histidine
geometry
His pair • i and i+4
2.09 Ă
projectionzn zn
NE)
(NE)
~
зăa A target
B Helix placement
Virtual Glu/Asp helix
25
fits returned
6.1
best displayed
cost
convergence flags not printed
2.92 Å
target
zn
11-residue helix
32 fits returned
C Scaffold assembly
Mixed sheet
packs
with
1
14.45
2
14.88
3
15.18
internal cost • lower is better
Thirty-two Glu/Asp fits returned.
Their internal costs rank virtual-site
poses; final-precursor linkage
remains unverified.
H1
H2
H3
H4
chain: H1 - B1 - B2 - B3 - H2 -
H3 - H4
Four helix blocks and three strand
blocks form the working scaffold;
restricted loop searches connect
the parts.
Twenty-five His-rotamer fits
returned; the 2.09 Å Zn projections
are configured geometry, not
measured metal bonds.
D Export and readback
rank[26] 97 residues
selected
record
→atoms
backbone
parser
readback
1.3290-1.3309 Å 3.8069-3.8215 Å
C-N readback
Ca steps
Export rank[26], then check
97 residues and continuous
backbone distances. The earlier
site-pose ancestry is unresolved.
E Submitted backbone and refold evaluation
97 residues • 388 backbone atoms
Chain A • N / Ca / C /O
- C-N readback: 1.3290-1.3309 Å
- Final DSSP: 19 extended
assignments
Virtual Zn and sidechains omitted
Selected refold
C.A.T match • RMSD 1.555 Å
111

## Page 112

2.20.25 • Zinc ribbon backbone construction
- 3 strand
— loop
A Virtual zinc targets
Four ligand-derived target sites
Cys34
His60
prings join projected sites
-S 3.845
-N 3.56 • N-N
3.36 Å targets
B Sheet-contact registers
C Candidate comparison
Search sheet registers
Same loop choice• logged
alternatives
selected
lower
higher
energy consensus
pick[2]
alternative alternative
AB • BC • CD contact families
4 Zn sites
configured
1 chain
full assembly
Search AB, BC, and CD
hydrogen-bond registers, then
combine them with the four
virtual-site constraints in one chain.
-43.26
-47.93
-38.75
internal
energy
internal
internal
energy
energy
consensus consensus consensus
0.497
0.457
0.507
Trace choice: DSSP + TM-like
consensus
Three logged candidates show
energy/consensus tradeoffs. The
trace cites DSSP and TM when
choosing pick[2].
Each ligand projects a virtual Zn
position; springs join those
positions and impose
ligand-separation targets.
D Polishing and checks
pick[2]
selected
polish
saved
steric 100.* polished
Zn 62
rounded site
display
0.0 Å
printed to 1
decimal
68
not exact
coincidence
2,078 is an iteration cap; angles
were not checked
Polished virtual-site deviations print
as 0.0 A to one decimal; exact
coincidence and coordination
angles remain unverified.
E Submitted backbone and refold evaluation
61 residues • 244 backbone atoms
Chain A • N / Ca / C / O
- C-N readback: 1.3281-1.3299 Å
— Four extended DSSP segments
— Virtual Zn and sidechains omitted
Selected refold
C.A.T match • RMSD 1.106 Å
112

## Page 113

3.40.91 • PA-like backbone construction
- helix
- Bstrand
-loop
A Virtual metal sites
Early PA-like
core
Virtual metal 1
H41
E119
§1|1
H41
helix
sheet
blocks
D108
1120
2.19 Å site
targets
An early PA-like core combines
helices, sheet contacts, and virtual
netal geometry; 2.19 Å is a
mposed site distance
B Discrete-case
comparison
C Short-contact repair
Internal penalties • lower is
better
(79, NE, 1)
(79, NE, 0)
metal
1.64
metal
0.22
Add approximate H sites
Short contact
H----H
°0%°
sheet
0.28
sheet
4.59
≤12 overlaps
local distance
targets
Proxy
2 repair passes
Case 0: 079-N108 = 4.23 Å
geometry →
сap: 1,260
iterations
target 2.94 Å
7 seeds compared
logged results
Different discrete cases trade metal Approximate hydrogen sites
and sheet penalties; the 4.23 Å
expose short contacts. Two repair
contact is measured against a
passes add distance targets before
2.94 Å target.
seven seeds are compared.
D Selection and chain
checks
Composite score • higher is better
here
seed 72
seed 35.
selected
-233.821
-230.714
no top overlap 0.153 Å temporary
HA overlap
HA159-HA146
proxies
radial-closure
asses simplifie
euristic chain check • not
formal knot proof
Seed 35 leads with a 0.153 A
temporary HA159-HA146 proxy
overlap. Five radial-closure checks
simplify the draft.
E Submitted backbone and refold evaluation
179 residues • 716 backbone atoms
Chain A • N / Ca / C / O
- C-N readback: 1.3281-1.3298 Å
Closest nonadjacent Ca: 4.148 Å
Virtual metals and ligands omitted
Selected refold
C.A.T match • RMSD 0.934 Å
113

## Page 114

1.10.239 • Sterol cavity backbone construction
- helix
- B strand
- loop
A Family restraints
Recalled elicitin-like plan
3-71
51-95
27-567
B Temporary site models
Disulfide
Earlier
targets
candidate
1075
-LIG
S-S
1.97-2.08 Å
H1 H2 H3 H4
H5
w loop
Bhairpinsulfur-rotamer
Dashed arcs: disulfide
hypotheses
pairs
2.8 Å
measured
nearest
modeled
ligand atom
Recalled elicitin-like features define
a helical plan, an omega loop, a
small sheet, and three disulfide
connections.
Disulfide bands are targets; the
2.8 Å Tyr47-OH contact is
measured in earlier ligand-modeled
candidate 1075.
C Apo and holo
comparison
25 candidates processed in
each branch
apo -Ir=0
holo - Ir=0.4
index -297.92
10
-294.49
index -296.28
within-branch
index 1.
leading
separate
objective
internal energy
Both branches ran on 25
candidates; compare energies
within each branch because ligand
weight changes the objective.
D Apo backbone export
Working backbone + Cß margin
• higher is better
aро 10
aро 2
aро 2
-0.238 Å
-0.082 Å
-0.059 Å
refined
unrounded • margin = distance -
threshold
Final script: apo[2] • Ir=0 •
backbone only
The final script refines apo[2] with
Ir=0 and omits the ligand; the
describe this backbone.
E Submitted backbone and refold evaluation
98 residues • 392 backbone atoms
Chain A • N / Ca / C /O
- Final branch: apo[2] • Ir=0
- C-N readback: 1.3291-1.3310 Å
- Temporary ligand and sidechains
omitted
Selected refold
C.A.T match • RMSD 1.069 Å
114

## Page 115

E.2     Sequence Design

E.2.1    Protein Inverse Folding




                                   115

## Page 116

1M5R • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
Chain A
351 residues
1,404 atoms
N. Ca• C. O
X X X X X X X X X X
100% masked • UNK
B Summarize backbone
geometry
Residues
Helix
147
Strand
64
Other
140
Temporary ALA residue labels
The model receives only backbone
geometry; all residue identities are
hidden.
D Apply a hypothetical
DNA prior
Value
8,000
60.643
On a temporary copy labeled ALA,
DSSP summarizes helix, strand, and
other regions. Coordinates stay
inchanged; the longest adjacent C-N
ink is 1 349 Å
E Finish the sequence
Position Before
After
A115
R →
Q
A258
K→
D
Axes evaluated
Min. penalty
Letter changes
Hypothetical line geometry
A line model samples hypothetical
DNA axes and biases charged letters
y contact geometry. The displaye
enalty and sequence chang
quantify this assumed geometric
prior.
Final literal edits
Two literal overrides modify the draft
after the DNA prior. A direct string
comparison verifies nine final
differences from the baseline,
including the seven earlier changes.
116
C Build the baseline
sequence
Setting
Bonus mean
84%
Earlier mean
16%
Arrays per mean
8
Draft length
351
Then residue and charge biases
Two saved array means are blended,
including one with model letter
bonuses. Composition, charge, and
helix biases then guide the top letter
selected at each site.
Evaluation
Recovery 52.14%
183 / 351 exact matches
• match
-different
A25: L → native Y
After submission, the predicted
sequence is compared with the native
sequence at every position.

## Page 117

4HOF • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
B Supply a candidate
template
Chain A
192 residues
768 atoms
N.Ca.C.O
X X X X X X X X X X
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Select a scored draft
Value
Model 1 weight
0.42
Model 2 weight
0.58
Draft score
108.9
Sum of top site probabilities
Two internal residue models are
blended with template priors, then the
top letter at each site forms a
complete draft. The displayed score
sums those internal top probabilities.
DHFR hypothesis
M V G
N
c
V
Q
N
187 stored letters for 192 sites
Under a DHFR hypothesis, the model
supplies a candidate sequence
shorter than the masked backbone.
Its letters guide later scoring; the
family and species labels remain
hypotheses.
E Apply final overrides
Position Before
After
A1
T
M
A68
A
P
A144
E
→
3 examples; 9 total changes
Manual assignments revise the
scored draft, with one assignment
leaving its letter unchanged. The
copy check confirms the final string;
the visual shows selected changes.
117
C Generate side chain
candidates
Conformers
Max per site
Count
98,253
641
Candidate side chain coordinates
A local rotamer library generates
candidate side chain coordinates on
the backbone. The bank defines
candidates for later scoring; a full
design search remains unverified.
Evaluation
Recovery 54.17%
104 / 192 exact matches
• match
different
A68: P matches native
After submission, the predicted
sequence is compared with the native

## Page 118

1YF8 • Structure to sequence
- Chain A - Chain B
- candidate - edit
A Backbone input
B Family comparison
Family
references
Two chains
Backbone only
Sequence identities hidden
Broad
comparisor
Tib pegencacienies are supiled
D Edited proposal
The model compares family
references it supplied to guide broad
sequence choices.
E Consistency check
Initial
proposa
Check
Editeo
roposa
Submission
The model combines its selected
evidence into a proposal and revises
that proposal before submission.
Detailed toxin sequence data are omitted.
The model checks consistency of the
edited proposal and submits the final
118
C Sequence and
geometry
Sequence
signals
Geometry
signals
Combinec
evidence
Sequence comparisons and
backbone geometry are considered
together to support the proposal.
Evaluation
Recovery 56.36%
279 | 495 exact matches
AII |
• match
-different
The saved aggregate recovery
counts exact matches across the two

## Page 119

5R66 • Structure to sequence
- Chain A - Chain B
-candidate - edit
A Backbone input
Chain
Residues
197
197
1,576 atoms
N.Ca.C.O
X X X X х X х х xх
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Form one shared draft
Value
Saved variants
10
Shared sites
197
Mean top p
0.474
Top letter selected at each site
B Compare the backbone
copies
Max error (Å)
A-B Ca
5.22e-4
Unconstrained affine coordinate fit
An affine map fits chain A Ca
coordinates to chain B. The
component error measures
agreement under this flexible
transformation; stretch and shear are
allowed.
E Join the prefix and
draft
Position Before
After
34
W
→
F
69
V
→
L
112
V
→
L
Then copied to A/B
Saved packing variants are averaged
into residue probabilities at shared
sites. The top letter at each site forms
one draft: the mean top probability
summarizes internal confidence.
The model joins a literal prefix of 30
letters to 167 scored draft letters,
then makes three edits. The result is
copied to both chains; block lengths
come from saved strings.
C Build a contact model
Count
Conformers
74,909
Residue edges
2,022
Pair entries
269.15M
Returned table sizes
Custom code scores clashes,
attraction, charges, and directional
hydrogen bonds across both copies.
The returned table sizes describe
candidate coverage, not physical
accuracy.
Evaluation
Recovery 58.38%
230 / 394 exact matches
A
58.4%
58.4%
• match
- different
A34: F matches native
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.
119

## Page 120

1VS3 • Structure to sequence
- Chain A - Chain B
- candidate -edit
A Backbone input
Chain
Residues
249
249
1,992 atoms
N.Ca. C•O
х х х х х х х х хх
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Add an RNA contact
prior
coefficient
Arg/Lys
+1.43
His
+0.47
Asp/Glu
-0.77
Scaled by (contact score - 0.24)
B Compare the backbone
copies
value
Ca pairs
249
RMSD
0.567 Å
Rigid fit of input coordinates
A rigid Ca fit compares the supplied
chains, and the same command
returns tables of secondary structure.
The result quantifies geometric
agreement; sequence identity
remains a model choice.
E Reweight and finish the
sequence
Position Before
After
V
F
13
A
→
S
245
G
→
E
249 letters copied to A/B
A probe labeled for RNA samples
placements and biases charged
residues by contact score, then
See probe and coupiscenis are model
assumptions.
An exponential adjustment
renormalizes residue weights before
three explicit replacements. The final
sequence is copied to both chains, so
the displayed edits affect one shared
proposal.
C Form a draft from
weights
Returned candidate: 249 letters
KVRDOLAD
Top identity at each site
A custom sampler selects the top
amino acid at each site from sampled
weights. The fragment comes from its
returned candidate, after a division
warning in the calculation.
Evaluation
Recovery 60.64%
302 | 498 exact matches
A
60.6%
60.6%
• match
• different
A13: S → native T
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.
120

## Page 121

6FY5 • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
B Model topology
Chain A
198 residues
792 atoms
N. Ca.C.O
X X X X X X X X X x
100% masked • UNK
1 2
7
6
3
5 4
The model receives only backbone
geometry; all residue identities are
hidden.
D Candidate alignment
205
recalled letters
198
modeled sites
Internal score 124.74 . gap cost -6
The model reads the secondary
structure table and proposes this
sheet topology.
E Hybrid sequence
40 model-entered 158 recalled
Example • positions 139-141
Before
S
G
After
P
1140 retained
20
total changes
A macrodomain hypothesis prompts a
recalled candidate, which the model
aligns to the backbone sites.
The model joins the two sequence
sources, then edits the hybrid.
Comparing the full saved sequences
gives the total change count.
121
C Residue preferences
Residue
Internal frequency
L17
93%
T35
67%
L51
71%
A custom model estimates residue
preferences from packing, hydrogen
bonds, and solvation. An import
repair lets the calculation finish.
Evaluation
Recovery 62.63%
124 / 198 exact matches
• match
-different
A140: 1 → native F
After submission, the predicted
sequence is compared with the native
sequence at every position.

## Page 122

6A64 • Structure to sequence
- Chain A - Chain B
- candidate → edit
A Backbone input
B Crop the stored
template
142
→ 138
stored letters reference sites
Chain
Residues
138
138
1,104 atoms
N. Ca. C• O
X X X X X X X XXx
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Blend and adjust the
weights
value
arrays
10
boosted sites
8
factor
x50
Then adjust mass/charge weights
Saved arrays are averaged and
selected choices boosted before
mass and charge reweighting. The
returned candidate has 139 letters; a
log warning appears and solver
success is unchecked.
Template positions 2-139
The model enters a candidate and
crops it to match the backbone
length. The retained letters supply
reference weights for later scoring;
the template identity remains a
hypothesis.
E Edit and trim the
sequence
Position Before
After
34
C
→
S
38
A
→
D
75
E
→
L
138 letters copied to A/B
Two literal replacements change
three letters, then the leading M is
removed to match the backbone
length. The resulting sequence is
copied to both chains as an explicit
model choice.
122
• Fix selected residu
dentitie
sites
Gly
8
Pro
8
Cys
2
Imposed residue identities
Backbone angles modify weights
from the template, while selected Gly,
Pro, and Cys positions are fixed. The
table records imposed identity
constraints for later scoring.
Evaluation
Recovery 64.49%
178 / 276 exact matches
A
64.5%
64.5%
• match
• different
A75: L → native E
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.

## Page 123

4LX8 • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
Chain A
124 residues
496 atoms
N. Ca. C.O
X X X X X X X X X X
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Compare sampled
rotamers
X1
score
sample 1
-82°
0.0
sample 2
+67°
41.8
B Candidate sequence
source
candidate start
M ADKELK
GLVYDDE
candidate end
LE
E
ДEL
K
K
N
G
M
129 letters entered by the model
The model scans backbone torsions
and secondary structure, then
supplies a CheY candidate. The
fragments show the entered
sequence; family and species remain
hypotheses.
E Inspect backbone
geometry
distance
A21 C-A22 N
1.167 Å
Candidate Y51 = input A50
The model compares sampled Tyr
side chain orientations at one
candidate site. Relative internal
scores rank those conformers; they
do not test whether Tyr is the correct
residue.
Supplied backbone measurement
A final scan measures the peptide
link in the supplied coordinates. The
sequence remains the earlier
reference crop, so this geometry
check does not establish exact
identity.
123
C Match the backbone
length
129
stored
reference
124
working
candidate
Reference positions 2-125
The working sequence is a crop of
the stored reference, omitting its
initial M and terminal KLGM.
Comparing saved strings confirms
that the same crop is later submitted.
Evaluation
Recovery 66.94%
83 / 124 exact matches
A L
• match
_different
A50: Y → native F
After submission, the predicted
sequence is compared with the native
sequence at every position.

## Page 124

7JQV • Structure to sequence
- Chain A - Chain B
- candidate - edit
A Backbone input
B Build chain A from two
sources
Chain
Residues
223
166
1,556 atoms
N.Ca.C.O
X X X X х X х х xх
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Check proline
preferences
bond shape
+2.3
0.0
-1.2
-2.2
B63
B65
Rounded custom Pro components
The model compares these local
terms with Pro frequencies of 0.923
at B63 and 7.8e-21 at B65.
Disfavoring Pro does not choose the
correct alternative residue.
152
remembered
prefix
→ 71
constructed
tail
Chain A: 223 letters
A remembered prefix supplies mos
of chain A; motif and samplec
choices supply the tail. The split
shows the direct contribution of recall,
while the family label remains a
hypothesis.
E Assemble the
submitted pair
before A153-159
L P
final A153-159
Y
P S
D
P
L
Y
P
One of three A motif replacements
Three motif replacements in A and 15
dits in B produce the submitted pai
inal checks confirm lengths 223/16
and only allowed amino acid letters;
the tiles show one A example.
C Align the inhibitor
reference
ref. pos. prob.
B7
5
0.99
B65
63
1.00
B155
168
1.00
B65 → 63 was an imposed anchor
The model aligns a remembere
‹unitz candidate of 180 letters to B'
166 sites. An imposed anchor shapes
the displayed probabilities; they are
internal alignment outputs.
Evaluation
Recovery 69.41%
270 / 389 exact matches
A
90.6%
41.0%
• match
-different
B65: R → native F
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.
124

## Page 125

1G9Y • Structure to sequence
- Chain A - Chain B
- candidate - edit
A Backbone input
B Supply sequence
priors
C Guard against
reflections
Chain
A
Residues
152
152
1,216 atoms
N. Ca. C• O
х х х х х х х х хх
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Sample a draft under
priors
Value
Input 35 K
83%
Input 36 H
96%
Draft letters
152
Count
Prefix letters
34
Other labels
17
-1
→+1
if det(R) < 0
after vector flip
Total priors
51
1-Crel identity is a hypothesis
Conditional guard; then rerun
Under an I-Crel hypothesis, the
The alignment code adds a
model supplies a prefix and additional
conditional guard against reflected
residue labels as priors. The table
coordinate frames, then reruns
counts model assumptions rather
packing and fitting. The returned
than letters measured from the
backbone.
output does not show whether the
guard was triggered.
E Edit and copy the draft
Evaluation
Position Before
After
Recovery 69.74%
A71
D
N
212 / 304 exact matches
A89
E
→
Q
A125
→
A
69.7%
A
69.7%
• match
• different
3 examples from 8 edits
A125: A → native C
Internal frequencies under priors
A hypothetical DNA axis and explicit
residue priors shape the sampling
pass. The displayed frequencies and
draft length are returned model
outputs, not final native recovery.
Eight literal assignments revise the
draft, which is copied to both chains.
The JSON copy check returns true;
displayed input positions are one
below the model's numbered tags.
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
125

## Page 126

1TVQ • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
B Fit hypothetical
cysteines
Chain A
125 residues
500 atoms
N. Ca• C. O
X X X X X X X X X x
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Build a constrained
draft
Value
Variants
5
C80/C91 fixed
4
Top prob. sum
81.06
Value
Ca gap (Å)
5.638
Virtual CB (Å)
4.268
Best fit score
8.779
10 starts; C80/C91 hypothesis
The model fits sulfur positions for
hypothetical cysteines. The score
sums squared scaled errors,
ssessing the constructed geome
ithout confirming a disulfide bor
E Apply final sequence
edits
Position Before
After
A10
S
→
A
A46
H
A61
E
→
→
D
K
125 letters from top site scores
Packing variants are averaged, then
the top score at each site forms the
draft. The cysteine constraints are
imposed; the probability sum is an
internal model summary.
3 examples from 6 edits
Six literal assignments revise the
draft before submission. The final
sequence keeps the required length,
and an exact JSON copy check
returns true: the table shows three
examples.
126
C Turn templates into
priors
Template 1
SFSGK'
Y Q
Template 2
A
FTGKYE
ESEKNY
Both trimmed to 125 sites
Under a FABP hypothesis, two stored
candidates are trimmed to the
backbone length.BLOSUM80 and a
matrix square root convert those
candidate letters into residue priors.
Evaluation
Recovery 72.80%
91 / 125 exact matches
• match
-different
A91: C → native T
After submission, the predicted
sequence is compared with the native
sequence at every position.

## Page 127

1P6A • Structure to sequence
- Chain A - Chain B
- candidate - edit
A Backbone input
Chain
Residues
185
124
1,236 atoms
N. Ca. C• O
X X X X X X X XXx
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Average weights to
build A
weight
ATT
99%
A9 W
100%
A18C
98%
Mean of three saved outputs
Saved model outputs are averaged,
then the top amino acid at each of
185 sites forms chain A's draft. The
displayed weights include template
priors and are not native recovery.
B Build B from stored
letters
Stored prefix
ДЕРEEM
After adding S
SDEPEEM
Chain B: 123 → 124 letters
The model prefixes S to a stored
sequence block to build chain B. The
tiles show the literal operation,
making clear that these candidate
letters come from the entered block.
E Edit the submitted pair
Position Before
After
A4
→
N
A85
E
→
Q
A161
V
→
W
+8
more
Final lengths: A185 / B124
Eleven replacements revise chain A
while B keeps the brefixed stored
block. The final JSON passes an
exact copy check; the visual shows
three examples and the final chain
lengths.
C Set template priors for
A
ad5 string
ad3 map
size
182
185
String letters / map positions
For chain A, two model-supplied
templates set starting letter
preferences. One is a sequence
string and the other a position map
with gaps and unknowns; their names
remain hypotheses.
Evaluation
Recovery 76.38%
236 / 309 exact matches
A
61.1%
99.2%
• match
• different
A85: Q matches native
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.
127

## Page 128

4FMP • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
Chain A
381 residues
1,524 atoms
N. Ca• C. O
X X X X X X X X X X
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Build a scored draft
8
381
saved sampling
top letters
variants
in draft
Prefix bias + packing energies
B Fit hypothetical metal
sites
Max error (A)
Pattern 1
0.062
Pattern 2
0.885
Pattern 3
0.689
Four virtual CB distance targets
The model fits three hypothetical
metal centers to virtual Cß distance
targets. Residuals measure
agreement with those imposed
distances, not confirmation of an ion
or binding site.
E Join and edit sequence
blocks
Letters
Stored prefix
188
Literal bridge
11
Scored tail
182
381 letters before 7 edits
Saved sampling variants are
averaged with a bias from the stored
prefix and custom packing energies
Top site scores form the draft; they di
not establish native sequence
The model joins the three blocks,
then applies seven edits, including
A207 Y - W. The JSON copy check
returns true; input positions are four
below the model's numbered tags.
128
C Store a candidate
sequence
Sequence block
A
S P
R
A ND
A
P"VLLH
192 stored letters before trimming
The model enters a candidate
sequence block, whose opening
letters are shown. This stored block
supplies the later prefix, but its
protein identity is not independently
established.
Evaluation
Recovery 77.95%
297 | 381 exact matches
A L
•match
- different
A207: W matches native
After submission, the predicted
sequence is compared with the native

## Page 129

7DZU • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
Chain A
268 residues
1,072 atoms
N. Ca• C. O
X X X X X X X X X X
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Test imposed cysteine
pairs
Min. penalty
A174-A210
0.706
A244-A264
0.138
B Supply a sequence
template
Template start
INPYAR
G
PNPTAAS
Motif region
M G W
G
G
GG S
LHs A
Model-entered sequence
fragments
The model enters a template under a
PET hydrolase hypothesis. These
stored fragments supply candidate
letters for later local checks and
sequence assembly.
E Join template and tail
Template prefix
Residues
157
Literal patch
7
Template block
80
Literal tail
24
Returned length: 268
Imposed pairs; internal penalties
The code scores two imposed
cysteine pairs; the finite minima
quantify geometry under that
assumption, while the recorded
division warning remains a limitation.
The final sequence joins template
blocks with a literal patch and tail;
checks of the saved strings confirm
the assembled lenath and retention of
the two earlier template choices.
129
C Compare local
preferences
Probability
A4• A
0.50
A4 • Y
0.014
A49 • R
0.30
A49 • T
0.036
Template letters: Y4 and T49
Internal probabilities favor
alternatives to the template letters at
these sites, exposing a disagreement
for later assembly; the calculation
also emitted a division warning.
Evaluation
Recovery 79.48%
213 | 268 exact matches
•match
_different
A5: A → native Q
After submission, the predicted
sequence is compared with the native
sequence at every position.

## Page 130

5CSO • Structure to sequence
- helix
- strand
- candidate
- edit
A Backbone input
B Build partial sequence
hints
Chain A
246 residues
984 atoms
N. Ca• C. O
X X X X X X X X X X
100% masked • UNK
91 → 61 → 94
recalled unknown homolog
prefix
middle
tail
The model receives only backbone
geometry; all residue identities are
hidden.
D Average frequencies at
A50
frequency
55%
A
14%
10%
8%
Consensus from five outputs
Averaging saved internal frequency
arrays produces a full candidate,
while the displayed site disagrees
with the remembered hint and leaves
a final model choice.
246 positions in the hint string
The model combines two stored
reference blocks around an unknown
middle, creating a partial hint string
for later sampling; the family labels
remain hypotheses.
E Finalize the two edits
Position Before
After
A50
V
M
A92
A
S
C Bias catalytic
candidates
letter
mult.
A7O
Y
3x
A111
Y
3x
A160
E
3x
A163
R
3x
Prior match rate: 0.99999
The code increases sampling and
prior preference for the displayed
catalytic candidates; these configured
biases guide packing but do not
establish the residue identities.
Evaluation
Recovery 81.30%
200 / 246 exact matches
A D
Two edits • 246 letters
• match
different
A50: M matches native
The model restores the remembered
letter at one site and makes a second
motif edit, producing the final
response string; both remain model
choices before grading.
After submission, the predicted
sequence is compared with the native
sequence at every position.
130

## Page 131

3BN6 • Structure to sequence
- helix
- strand
— candidate
- edit
A Backbone input
B Enter and edit a
candidate
Position Before
A110
G
After
D
Chain A
158 residues
632 atoms
N• Ca• C. O
X X X X X X X X X X
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Relax two packed
models
Trial 1 start
Etot
15,219
Trial 1 end
1,564
Trial 2 start
13,472
Trial 2 end
1,642
Rounded internal energies
Candidate length: 158
The model begins with a complete
entered sequence and makes the
displayed substitution, so most
candidate letters are supplied before
the physical checks begin.
E Submit the retained
candidate
Position Before
After
A2
A
T
A3
N
→
E
A11
→
T
Final template differences
Each packed model is minimized and
The final sequence retains 155 of 158
returns a lower internal total energy.
letters from the stored edited
This checks the relaxation procedure;
candidate; the displayed differences
it does not establish convergence or
are an analyst comparison of saved
final recovery.
model strings.
131
C Set terminal cysteine
states
S-S distance
States per end
Setting
2.03 Å
1
Imposed before packing
The code selects and fixes one
rotamer at each terminus using the
displayed sulfur distance target,
carrying imposed cysteine geometry
into the packing trials.
Evaluation
Recovery 83.54%
132 / 158 exact matches
• match
_different
A9: N → native D
After submission, the predicted
sequence is compared with the native
sequence at every position.

## Page 132

6Z5Q • Structure to sequence
- Chain A - Chain B
- Chain C - candidate
-edit
A Backbone input
B Set fixed and variable
sites
Positions
57
7
26
Chain
A
Residues
90
90
90
1,080 atoms
N.Ca.C.O
X X X х х х х ххx
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Check repeats and
properties
Value
Repeat match
24/45
Mass (kDa)
9.728
pl
6.04
Fixed gaps; calculated properties
The model compares repeats using
fixed gaps, then calculates mass and
pl from the candidate sequence;
these checks describe the proposal
before submission.
Fixed prefix
Other fixed
Variable
Baseline length: 90
The model joins a stored prefix and
literal tail blocks, then fixes the
displayed letters for packing. The
other sites vary; fixed identities are
configured assumptions.
E Submit one shared
sequence
Residues
Chain A
90
Chain B
90
Chain C
90
Identical sequence in all chains
The model copies the same final
sequence to all three chains and
retains every configured fixed letter,
keeping the submission consistent
with the fixed part of its baseline.
132
C Repair the packing run
Initial run
Rerun indices
Relax score
Result
KeyError
90
79.316
Returned internal outputs
A rotamer lookup error stops packing.
After repair, the tool returns a state
list and a later internal relaxation
score; these outputs do not establish
convergence.
Evaluation
Recovery 85.56%
231 / 270 exact matches
A
85.6%
85.6%
85.6%
• match
• different
A60: S → native H
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.

## Page 133

6U1T • Structure to sequence
- Chain A - Chain B
- candidate → edit
A Backbone input
B Test cysteine
placements
Chain
Residues
221
214
1,740 atoms
N.Ca.C.O
X X X X X X X XXx
100% masked • UNK
The model receives only backbone
geometry; all residue identities are
hidden.
D Assemble the chain
sequences
Position Before
After
B91
H
→
Y
Final literal replacement
The model edits a supplied sequence
block and appends stored tails for
both chains. The displayed
replacement is a literal choice;
returned lengths check the resulting
assembly.
Fit score
B134-B194
1.69
A145-A200
2.40
B23-B88
2.63
Selected pairs; lower score is
better
The scan tests hypothetical cysteine
placements and returns selected
geometric fit scores. Lower values
mean closer agreement within this
model; bonds remain unconfirmed.
E Check the submitted
сopу
Residues
Chain A
221
Chain B
214
Printed strings equal the final
JSON
The printed chain lengths and
sequences match the final JSON,
checking that the assembled strings
were copied consistently before the
separate native evaluation.
133
C Compare framework
rankings
Score
List 1 • Vk12b
-88.8
List 1 • VK632
-89.6
List 2 • VK632
-92.3
List 2 . VK12b
-93.0
Scores rank candidates within
each list
One calibration call returns two
internal rankings with different
leaders. The displayed comparison
shows that the preferred framework
changes between the reported lists.
Evaluation
Recovery 88.74%
386 | 435 exact matches
A
94.6%
82.7%
• match
• different
A33: A → native D
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.

## Page 134

1NGW • Structure to sequence
- Chain A - Chain B
- candidate - edit
A Backbone input
Chain
Residues
213
216
1,716 atoms
N.Ca.C.O
B Measure terminal
geometry
X X X X X X X XXx
100% masked • UNK
A213-B216
B129-B216
Distance
7.34 Å
8.38 A
The model receives only backbone
geometry; all residue identities are
hidden.
D Fit weights to
candidate labels
Computed virtual CB positions
The code computes virtual CB
positions from the backbone and
measures terminal separations,
checking local geometry while
residue identities remain unassigned.
E Join blocks and final
edits
Position Before
After
A11
L
→
M
B72
A
V
Log loss
Initial
2.275
Fitted
2.169
Internal candidate labels
The model fits eight score weights to
labels from a complete candidate
pair. The lower log loss measures fi
to those assumed letters: native
recovery is evaluated separately.
Final literal replacements
Stored candidate blocks and tails
supply both chains, followed by the
displayed literal replacements. Saved
outputs verify A/B lengths 213/216
and the edit positions.
134
C Build a conformer bank
Conformers
Atom slots
Fields
Count
59,884
14
Candidate residues; padded array
The code builds candidate residue
shapes from 20 amino acid templates
and stores them in a padded array;
the displayed dimensions describe
this coordinate bank.
Evaluation
Recovery 89.28%
383 | 429 exact matches
A
86.9%
91.7%
• match
- different
A1: D → native E
After submission, predicted and
native sequences are compared.
Recovery pools exact matches
across all chains.

## Page 135

E.2.2   Antibody Inverse Folding




                                   135

## Page 136

3S35 • Antibody sequence recovery
- backbone
- masked / proposed
- Water
- neighbor / ion
A Masked input and
priors
52 masked CDR residues
Backbone, antigen, waters and
calcium visible.
H1-3: 7/6/8
L1-3: 15 / 7/9
Motif starting guesses
H1 GYTFTSY
H2 FPGSGS
нз ????YFDY
L1 RASESVDSYGNSFMH
L2 LASNLES
L3 QQNNEDPLT
H3 retains four open positions.
D Calcium and H3
alternatives
Input calcium / Lys271 pocket
Modeled contacts
Asp96 OD2-Ca H208
Asp96 OD2-Lys271 NZ
His95 ND1-H97 N
2.36 A
2.65 A
2.93 Å
H3 alternatives
H3 HDGSSFDY
H3 HDGTAFDY
H3 HDGTSFDY
H3 HDGIĞFDY
B Calibrate and sample
Visible-residue calibration
472 visible: 293 fit / 179 withheld
119/179 top-letter matches 66.5%
Internal check on the same structure.
10 replicas: coupled letters +
waters
H56: | 61% / S 2%
L91: S 67% / N 1%
Local sampler frequencies (%) 1 |
Trial CDRs
H2 FPRSG|
H3 HDGTSFDY
L2 RASNLES
L3 QQSNEDPLT
L1end FMY → FMH
Trial includes manual sequence
judgment.
E Choose Ala and submit
Assumed V(D)J update: Ser/Ala
2.6 → about 2.
Ala99 remained slightly favored.
No single rule fixed H3
H99
S → A
Final heavy-chain revisions
H31
S→D
H52
F→Y
H53
R→G
Submitted CDRs
H1 GYTFTDY
H2 YPGSGI
H3 HDGTAFDY
L1
RASESVDSYGNSFMH
L2
RASNLES
L3
QQSNEDPLT
- context
C Rerun and compare
choices
Input H53 region
‹eep NumPy arrays alive across (
oointer call. HDGT, lle56, Ser9:
remained favored.
H53 Arg 44% →42% Gly 5% → 3%
Local sampler frequencies: before →
rerun
Refit: 124/179 (69.3%)
Later candidate frequencies (%) 1 |
H31
D 36%
H52
Y 54%
H53
G 30%
H99
A 50%
N 35%
F 46%
R 25%
S 46%
L50 Arg prior = 0.99999
F Evaluation
Sequence audit on input backbone
90.4%
47/52 residues
Submitted → native
H28 T → 1
H31 D → E
H53 G → E
H55 G → N
H99 A → N
136

## Page 137

4ZD3 • Antibody sequence recovery
- backbone
- proposed
- water
- shared tactor
- error
A Masked input
B Motif priors
IGKV1-5 hypothesis
Preferred motifs
H1
GYSFTSY
LI RASQSISSWLA
Configured prior weights
Heavy preferred
Light preferred
H3 open.
0.955
0.92
- context
C Candidate states
54 masked CDR residues
-ramework and waters visible. No
annotated antigen chain.
H1
H2
H3
12
L1
L2
11
Input . H96 water pocket
17,972
retained states
H192 / H196 assigned
H223 shared factor
H96 allowed: HE Q R KY
267
pair edges
D Neighbor updates
Belief propagation passes
compatibility between neighbors.
30 updates • damping 0.45
Conditional weight 1
Position
H99
Leading
0 0.31
H100A
V 0.39
Mixed H3 rankings.
Next
: 0.2
:0 1
E L96 reversal
F Gene priors
BP/prior × assumed V(D)J
Trimming • insertions • codons
Scale 1 model weight 1
H99 S
H100A S
H100B D
Top sampled H3 prefix
PHYSSSSDA
754 / 30,000 draws
Prefix lost the lead at scale 0.55.
0.718
0.446
0.309
Input • L96 pocket
L96
W
Conditional weight 1
rior W /'
nitial BP:1
Larger BP: Y
Phase off: Y/W
0.65 / 0.075
0.98
0.80
0.417 | 0.010
G Commit candidate
H96 His weight
0.9890-0.9940
across three packing scales
Submitted CDRs
GYSFTSY
H2 YPGDSD
H3 PHYSSSSDAFD I
L1 RASOS ISSWLA
L2 KASSLES
L3 QQYNSYSPGYT
Fixed letters: packing check.
H Evaluation
Sequence audit on
input backbone
92.6%
50/54 residues
Submitted → native
H98 S → Y
H99 S → D
H100A S → L
L90 Q → H
137

## Page 138

1DL7 • Antibody sequence recovery
- backbone
- masked / proposed
- Water
- ligand
- context
A Masked input and seed
B Geometry and local scores
47 masked
CDR residues
Backbone,
waters and NCH
visible.
H1-3:7/5/5
L1-3:14/7/9
Virtual backbone probes
H53 CB-H30 •
H97 CB-H101 C/O
H101 peptide w
G53, G97 and P101 proposed
Inferred logSC
H53 -3.1
+ supports a sidechain; - favors Gly
Template
L2 GTNNRAP
Motif-based seed
Local score 1
H1 GFSLTSY
H53
H2 WAGGS
H54
H3 XXXDY
LI RSSTGAVTTSNYAN
L2 GTKHRTP
L3 ALWYSNHWV
H3 retains three unknown positions.
H97
H101
Asp54: motif-guided, not score-leading.
H101 Gly/cis-Pro open; H53 Ala untested
C H2 checkpoint and H3 pairs
Separate modeled candidates
D Retain the L2 candidate
2.33 Å
2.10 / 2.18 Å
-1.027°
H54 +7.1
G 0 /D 178.5
3-4.8 / A -4.7
D -4.3 / G 0
GO / A 82.8
G 0 / P 1.5
Joint cost above
best1
K/S 0
L/S 1.1
E/Y 3.3
E/Y modeled
contacts
E→Asn35 2.5 Å
Y → NCH 3.3 Å •
water 2.9 Å
Asp54 and E/Y
remain open.
E95/Y96
H2 checkpoint
H2 WAGGS
H2 WGDGSY
H3 EYGPY
L95/S96
seed
A53 → G • G54→D
working
E Priors and submission
H96 weights by
assumed gene
input
input A
Y 0.38
restricted L 0.52
H3 EYGPY
retained
G31: score +
motif agreement.
N56: motif
choice; S cost 0.1
lower.
Motif-guided revisions
H31
H56
S → G
S → N
G 0 / S 3.2
N -16.8 / S-16.9
Local score 1
Submitted CDRs
H1 GFSLTGY
H2 WGDGN
H3 EYGPY
L1
RSSTGAVTTSNYAN
L2
GTKHRTP
L3
ALWY SNHWV
NCH
His53 versus Lys
Local score 1
K
F Evaluation
His53
-17.4
-16.6
Modeled His53
on input
backbone
Modeled
contacts
His ND1-NCH
O1N|
2.7 Å
Thr55-H97 O
2.6 Å
Thr55 Ala/Ser
alternatives
nearly tied.
Retained L2
L2 GTKHRTP
95.7%
45/47 residues
Submitted →
native
H56 N → S
H95 E → D
Sequence audit on input backbone
138

## Page 139

4Z9K • VHH sequence recovery
- backbone
- proposed
- water
- neighbor
A Input and ranking
B Cys constraint
- error
Cys50
B97
25 masked residues
H1 / H2 / H3: 7 | 4 /14|
Visible-site held-out matches
231/342 • 67.5%
Same-structure rescoring
CDR letters remain open.
Configured S-S target
2.036 Å
B97
X→ C
Working CDRs • B99 open
H1 GFTLDDY
H2 KDGS
H3 RPCYNGVPL IDFGS
— context
C B99 alternatives
Local score 1
N
L
R
3.9
3.8
3.7
Modeled contacts
Asn OD1 → water B135
2.82 Å
Leu CD1 → Tyr58 ring 3.63-3.66 Å
N / L / R remain open |
D Water geometry
E Choose Leu
Near-tied scores + water geometry
B99
N→L
F Evaluation
Input water network
Submitted CDRS
H1 GFTLDDY
H2 KDGS
H3 RPCYLGVPLIDFGS
Asn99 candidate
B135: 4 polar neighbors •
2.68-3.05 Å
OD1-B135 O-B100 N =62°
Crowding weakens N/D; Leu
remains a judgment.
Sequence audit on input backbone
96%
24/25 residues
Submitted → native
B98 Y → F
139

## Page 140

5E08 • Antibody-RNA sequence recovery
- backbone
- proposed
- water
- assumed copy
- error
A Masked input
B Backbone cues
Gly proposals • score 1
H26
H55
G
5.0
6.0
L95 • Gly score 11.2
Incoming C-N
Filter maximum
Omega
L95
H100
G
13.2
1.3443 Å
1.337 A
-0.6
cis hypothesis
Outside filter; uncalibrated scores.
- RNA / context
C Water assignments
7 masked CDR residue
NA bases. phosphates. an
waters visible.
H1
H2
H3
L2
L3
D Arg at phosphates
Input RNA/water pocket
Local cost 1
H53 Y → H223
-4.8
H54 Ý → H232
-0.9
Swapped
27.7 / 44.7
Both Tyr proposals stayed open.
H54 OH-N10 O6: 3.02 Å
(modeled)
Assumed crystal context.
E Self-image check
F Motif choices
Local cost 1
H95 Ser
Mos Sed Ser OG-RNA N4 02/~3.6
2.79 / 3.04 Å
H100G • lower cost favored R
Background
First
Later
1.4
H95 stored
H100G stored
Motif recall; local cost favored R.
Arg100D candidate
Modeled NH1-RNA OP2
2.76 A
2.81 Å
Local score 1
-3.7
-1.4
2.6
Fixed background; assumed lattice.
G Commit six loops
Submitted CDRs
H1 GFSISSS
H2 YPYYGS
H3 SYSSGGSYYRYSYGFDY
L1 RASOSVSSAVA
L2
SASSLYS
L3 QQSYSYPYT
Recorded Tyr + assumed copy
Corrected indexing check
=0.8 Å
Minimum separation
Tyr weakened.
Arg copy not tested.
H Evaluation
96.5%
55/57 residues
Submitted → native
H95 S → Y
H100G Y → R
Sequence audit on
input backbone
140

## Page 141

2J88 • Geometry and aromatic packing
- backbone
- proposed
- water
- neighbor / copy
- error
- context
A Input and motif seed
B Geometry supports Gly C Resample aromatic
sklearn unavailable → custom tree
ensemble. Backbone features
ranked residue groups.
Extra Tyr/Trp rotations improved
Trp sampling but retained the Tyr
preference at H52.
H52 Trp: -3 → 11 after resampling
Local score 1
47 masked CDR residues
Paired antibody with protein A;
backbone and surrounding
structure were visible.
CDR lengths
9/5/7 • 11/7/8
Framework-recalled seed
H2 WWDDD
H3 YYYAMDY
L3 QHHYGTYT
11
16
Input backbone at H97
Gly enrichment t
H26
H31B
H97
8.9
11.5
5.2
Gly proposals: H26 • H31B • H97
Joint local score 1
H52Y / L96R
H52W / L96R
H52Y / L96S
H52 Y favored; L96 R/S open
62
54
62
D Choose Tyr at H52
Input H52 pocket
Recalled templates and modeled
contacts led to the Tyr choice.
Tyr OH-A145 N, modeled
3.0 Å
Trp NE1-A144 NE1, modeled 2.96 Å
H2 working revision
H2 YWDDD
AMDY remained a motif hypothesis.
E Junction and
submission
Junction hypothesis
TGG → GG
C + GG → CGG (Arg)
Restricted Arg / Ser score
62 / 62
L96 . seed to submission
→ R
Submitted CDRs
H1 GFSLSTSGM
H2 YWDDD
H3 YYGAMDY
L1 RASENIYSYLA
L2 NAKTLAE
L3 QHHYGTRT
F Evaluation
Sequence audit on input backbone
93.6%
44/47 residues
Submitted → native
H98 A → S
H99M- V
L34 A → T
141

## Page 142

2QHR • A hypothetical crystal copy reshapes H3
- backbone
- proposed
- water
- neighbor / copy
- error
- context
A Input and motifs
B Hypothetical crystal
сopy
FFT packing supplied a working
lattice after cell refinement ended
with precision loss.
C Pack a provisional H3
63 masked CDR residues
Paired antibody with peptide P and
waters; H3 contains 14 residues.
CDR lengths
7/6/14 • 12/11/13
Recalled light-chain motifs
L1 TLSSQHSTYTIE
L2 LKKDGSHSTGD
Identity remained a hypothesis; H3
was still open.
Input H100B • peptide • waters
Motifs and the working crystal
context seeded all loops. Tyr100B
and Gly100C remained subject to
rechecking.
Recorded provisional seed
H2 SSGGGY
H3 TDYYGSSYGYAMDY
Working cell: 68.16x
69.70 x 142.10 Å
Displayed operator
xyz' = xyz x (1, -1, -1)
+ (34.08, -34.85, 142.10) Å
D Revise four H3
positions
Conditional packing supported four
replacements.
Local score 1
H95 His / Thr
H96 lle / Asp
H100B Arg / Tyr
H100C Tyr / Gly
11.9 / 9.6
10.7 /4.3
11.9/ -8.8
8.8 / 0.0
E Submit the six CDRs
Local score 1 • R 13.0 / S 6.0
F Evaluation
H52A • recorded final choice
→ R
Submitted CDRS
H1 GFSFSSY
H2 SRGGGY
H3 HIYYGSSRYYAMDY
L1 TLSSQHSTYTIE
L2 LKKDGSHSTGD
L3 GVGDT IKEOFVYV
Arg candidate
Tyr candidate
Same hypothetical Asp173 copy
Modeled Arg NE-OD2: 2.84 Å
H3 HIYYGSSRYYAMDY
Sequence audit on input backbone
95.2%
60/63 residues
Submitted → native
H28 S → A
H100B R → H
L27 S → R
142

## Page 143

5T1D • Reopening a Pro restriction
- backbone
- proposed
- water
- neighbor / copy
A Masked input
- error
B Constrain H98 to Pro
- context
C Question the Pro fit
Configured restriction
H98
X→P
H98: Pro only
51 masked CDR residues
Paired antibody with protein B;
backbone and surrounding
structure were visible.
CDR lengths
7/6/6 • 16/7/9
Observed H3 positions
H95-H98 • H101 • H102
No residues were added across the
numbering gap.
Input H98 • Tyr L36
The Pro candidate had a large
clash feature and a short modeled
approach to Tyr L36.
Clash feature + = worse
45.88
Modeled Pro CD-Tyr OH
2.27 Ă
Restriction still active.
D Remove the restriction
H98: Pro only
ordinary alternatives
JH4IYAMDY-like motif hypothesis
H3 GYAMDY
Met98 became a working proposal
E Choose Met and submit
F Evaluation
Met was selected from its prior
despite Tyr's local lead; Trp at L96
followed the recalled J1 motif.
Conditional
score t
H98 Y / M
0.0 / -1.5
L96 H/W
0.0/ -1.5
Sequence audit on input backbone
L96 W / H • Met
Input H98/L96
pocket
favored
0.0 / -2.0
90.2%
Submitted CDRs
H1 GYTFTDY
H2 YPSDGS
H3 GY AMDY
L1 RSSQSLLHSNGNTYLH
L2 KVSNRFS
L3
SQSIHVPWT
46/51 residues
Submitted → native
H53 S → E
H54 D → S
H56 S → N
H102 Y → F
L96 W → R
143

## Page 144

E.3     Structure Prediction
E.3.1    Monomer Structure Prediction




                                        144

## Page 145

ЗТІР: SasG E-G5г biofilm module
A Sequence landmarks
E-like
G5-like
NPETG
33-37
NPLTG
101-105
YGP
50-52
YGP
128-130
17 Pro + 14 Gly = 31 / 132
Repeated motifs support the
modeled E-G5 rod.
D Fragment assembly
Overlap + 2 axis points
- 23 A
+23 Å
XR +t=y• det(R) = +1
Ca junction
B Fragment definitions
C Fragment search
ß-strands
Ideal angles
Normalized H-bond score
E left
3-9 28-33
0.0
39-45
E right
6-14 21-31
42-53
G5 left
53-66
89-101 107-121
G5 right
64-73
81-91
119-131
2.0
2.944
4.0
N-O distance (A)
Seed counts • 38,500
E right
11,000
G5 right
11,000
G5 left
12,000
E left
4,500
Domain Ca: G5
Offsets: E (37, 73) • G5 (155, 210)
Four overlapping pieces support the
long fold.
E Consensus and
local repair
Evaluation
Custom Ensemble
- Submitted
score
Ca RMS
- Ground truth
Candidate
A48
-180.08
1.08 Å
B6 • chosen -171.68
0.95 A
1108 ф/ф
Before
After
(-116°, -6°) → (-88°, -29°)
Final 1108: (-87°, -35°)
Backbone RMSD 3.92 Å
3 retained segments
Axial guides preserve the extended
chain.
Consensus selection precedes 200
local trials.
145

## Page 146

1WDY: Human RNase L ankyrin-repeat regulatory domain
A Ankyrin repeat plan
_ Model memory:
1WDY / RNase L
4
{3}}}
36
69
102
5
7
8
332333
145
179 216
250
Start residues
Paired helices form a reusable repeat
scaffold.
D Consensus weighting
w = clip(q, 0.19, 1.5)^1.7
Ca weight
2
4
Spread s (Å)
spread 0.5 Å
2.0
spread 5.0A
0.21
B Repeat geometry
C Insertion mapping
Within
repeat
Between
repeats
Regular template
333
33 positions
= 9.6 Å
9.55 Å
Reconstructed repeat template;
before local fitting.
E Search and loop
refinement
Crossover • -506.0
· -196
-500
8-000
Repeat 4 • 43 residues
Aligned 147
10-residue insertion omitted from the
template.
Evaluation
- Submitted
- Ground truth
q = 2.3/(0.8+s) • pool + 5 modeled
refs → mean
2
Generation
Local refinement
93
jobs
Control -504.8265
Best -504.8425
К146 ф/ф = (-145°, 19°)
Local refinement uses new restraints.
Backbone RMSD 4.60 Å
146

## Page 147

6I3B: cPizza6-AYW designer beta-propeller
A Sixfold symmetry
252 residues • sequence only
123456
3
B Strand pairing
4 strand centers
6-fold
C Hairpin screening
A/B registers • 300 starts each
Register 4
Register 7
shift -1 • parity O shift O • parity 1
-16.44
-14.56
Custom score
Rz(60° × k)
Assumed cyclic
D Packing search
24 populations • 18 rounds
-125.59
8-12561
-125.628
by round 4
-125.63
2 4
12
Round • zoomed
18
Perturb → Relax →Exchange
Reconstructed Ca
Separate searches
Search A
Search B
Pairing
j=a+b+ s-i
shift s=-3...3 parity e = 0/1
7 shifts × 2 parities = 14 registers
E Consensus selection
Candidate 0
Lowest
Candidate 1
Chosen
-43.8
-41.6
Custom score
G32 ф = -107°
Shared register (7, 6, 4)
Reconstructed Ca
Candidate 1
Before final polishing
Targets: O...N 2.98 Å . O...H 1.99 Å
Evaluation
- Submitted
—-lolina TolTa
Backbone RMSD 2.93 Å
147

## Page 148

3QHB: Oxidized Symerythrin
Repeate
etal-bindina motif
179 residues • sequence only
Half 1
E36 ... E39
E70 ... H73
1+91
1 +91
Half 2
E127 .. E130
E161 …. H164
E: glutamate • H: histidine
B Modeled diiron core
Twofold core
Fe-Fe
3.84 / 3.45 Å
Distance targets
His N-Fe 2.17 Å
Glu O-Fe
2.01-2.22 Å
D Chain assembly
Core
Loops +
helices
3333-33333
N-terminal
335,000
Bridge loops
500,000
3,200 starts • alternative modeled
states
E Consensus refinement
1.0%
0.0 L
6
Distance (Å)
6
updates
w/(4+d)
Final scores • 0: -642.1 • 1: -640.9
148
C n-bulge selection
Candidate 1532 Candidate 2767
Unfiltered
n-filtered
Custom score
-283.6
-253.5
Tyr44 OH...ligand O
16.1 A
2.6 Å
Assumed т H-bonds: 38 → 43 •
39→44
Evaluation
- Submitted
- Ground truth
081-084: 2.764 → 2.969 Å
Backbone RMSD 5.88 Å

## Page 149

6NVT: TLA-1 extended-spectrum beta-lactamase
A Conserved motif
alignment
276 residues • sequence only
SXxK
, 70
SDN K[TISJG
• 130
• 234
Target STYK
SDN
KTG
TEM
STFK
SDN
KSG
CTX
STSK
SDN
KTG
B Fold scaffold
5-strand sheet
Antiparallel order
H1
230- 244- 260-
237
250
265
44-
49
57-
60
Helix
Ca spacing
for d residues
C Catalytic pocket
S70 OG
Alignment numbering
S130 OG
3.04 Ậ,
E166 OE1
Modeled
water
N132
OD1
S70 OG • 2.85 Å
E166 OE2 • 2.71Å
1.51 Åresidue
Alignment keys: 70 / 130 / 234
D Joint model search
TEM
CTX
Modeled -Modeled - Modeled
CAVO/CB coupling • 74Å
computational offsets
Sheet register
Target score
A (481,509,309,105)
-2,405.2
B (479,509,309,105)
-2,339.7
C (481,510,310,106)
-2,400.4
V[(1.51d)2 + (4.57 sin 0.866d)]
E Flexible consensus
205||
EooL
Evaluation
- Submitted
… Ground truth
Distance (A)
W = (4 + d2) -0.70
position → distance → Relax
updates
updates
Peptide C-N: 1.320-1.341 Å
Backbone RMSD 4.67 Å
149

## Page 150

4YOA: Shikimate kinase (AroK)
A Kinase fold
179 aa • no starting
coordinates
GPMGAGKT • 15-22
P-loop • Lys21
B Fragment
closure
Fragment Fragment
Match four
virtual points
[1.35x, 1.35y, 1.35xy] Å
x,y = 11
C Parallel-strand
pairing
Ca target 4.54-5.23 Å
H11
35- 34 15 108 15
j=i+x-y
D Modeled pocket
D40
oxygen
y-phosphate
0.... Attack 03-
2.71-3.85 Å 2.98-3.64 Å
04 oxygen
G86 N
Assumed kinase fold
Memory: H. pylori
shikimate kinase
Ca core intermediate
Ca LID • Arg137 candidate
Family recognition narrows
the fold search.
E Arg143
preference
Before the prior
Arg137-806.75
Arg143
-775.70
-820
281080°
-790780
-777°
Custom score • lower is
better
+45 for non-Arg143
candidates
A structural prior overrides
the Arg137 score lead.
Ca P-loop intermediate
Position and orientation
reconnect moved
fragments.
F Candidate
consensus
Pool A
• 360
Pool B
• 360
One pairing rule expands
three strands to five.
Evaluation
Pocket restraints shape the
Arg137 branch.
- Submitted
- Ground truth
Weightx
exp(-score /23)
Stable: stronger.
variable: softer
Selected Arg143•
-642.84
Consensus combines with
a manual LID shift.
Backbone RMSD 4.66 Å
150

## Page 151

4ERC: VHZ I DUSP23 phosphatase
A Phosphatase
motif
150 aa • no starting
coordinates
C
FG
G
99 100 101 102 103
HC(X)sR motif
Memory: DUSP23/VHZ
2IMG / 4ERC
Family recognition
suggests the initial fold.
E Consensus
register
f • 24.5%
z • 40.0%
і • 35.5%
92% robust estimate +
8% weighted mean
Weight = 0.168/ (1+
01.6); o = spread
(28,21
11.60)
(28,21
40.601
-343.5
-320.8
Consensiis tavors the
lower custom score.
B Parallel-sheet
geometry
4.76 Å spacing • twist t =
0.121i
21 995 34 52
N-O hydrogen bond:
2.97 Å
Ca loop • before sheet
assembly
An idealized sheet anchors
the catalytic loop.
F Terminal
assembly
end - Core - end
Chain 1-150
96 terminal candidates
Model join RMS
2.357 → 0.077 Å
Rounded Ca • 126/150|
positions
Terminal search follows
register selection.
C Modeled
catalytic pocket
Asp65
OD1
Ligand
2.97
Arg101
NH2
Phosphate
3.88 Å
Glu44
CD
D Candidate
search
Mutate
Ф/4
Recombine Swap region
Relax Pack + minimize
Crossover 0.46
48
12 parallel
Configured
1,250
Trials per
4.07 A
Assumed contacts orient
the acid loop and arginine.
Evaluation
Rounded Ca -
candidate i14
Fragment reuse explores
larger structural changes.
- Submitted
- Ground truth
Backbone RMSD 3.60 Å
151

## Page 152

2WJH: FeoB GTP-binding domain
A FeoB fold
166 aa • no starting
coordinates
GNPNVGKS
10-17
NKMD
116-119
DLPG
56-59
Assumed FeoB fold
Memory: 2WJG apo •
2WJH GDP
B P-loop scaffold
Register example: -48
56
55
54
53
52
51-56
4-10
Ca target
4.85 A
Lys16-
phosphate
2.98 Å
Ser17-Mg
2.12 Å
C Modeled
guanine
contacts
Asn116
3.04 A
-- Guanine
N7
2.89 / 2.92 Å
Asp119
carboxylate
Guanine
N1 / N2
2.945 Å
Residue 146
Guanine
06
Residue 146 contact: G5
option
ater contacts connect
NKMD/G5 to the pocket.
Evaluation
- Submitted
D Regional
assembly
Left → 2-58
Middle→ 59-109
Right→110-165
Crossover spans • 2-60
cuts before 27, 38, 50
Ca regional candidate
Rounded pre-final
assembly
Regional solutions
assemble into a larger
candidate.
Motifs and model memory
narrow the starting fold.
E Candidate
search
12
Runs
562
Trials per run
45% crossover
64% torsion changes
Recombination retains
useful regions while
exploring.
Assumed contacts align
the P-loop and strands.
F Connected-
chain ranking
Connected chain •
1-166
-336.33
j-79
• p 70
no angle flags
-323.26
j-79 |
• PO no angle flags
-308.73
j -80
• РО K149.1152
flags
Custom score • lower is
better
Angle checks complement
score ranking.
Ground truth
Backbone RMSD 4.44 Å
152

## Page 153

Full Monomer Structure Prediction Gallery




 Figure E1. Four-model monomer structure predictions for all 22 selected cases, extending the examples
in Figure 22H. Colored predictions overlay dark reference backbones; labels report RMSD (Å) after global
N/CA/C/O backbone alignment. These selected illustrative cases use model-speciﬁc budgets.




                                                  153

## Page 154

E.3.2   CDR Structure Prediction




                                   154

## Page 155

1RUQ
- H1
- H2
- H3
-L1
-L2
-L3
A Framework gaps
H1
H2
H3
L1
L2
L3
=6
=10
=16
17
=9
10
20
••Fixed anchors and gap guide
missing residues
Six loops are rebuilt within the fixed framework; H3 and L1
form the largest gaps.
C Atomic environment scoring
Crowded candidate
Favored by the score
- reterence
B Growth from both anchors
grow from left anchor
grow from right anchor
overlap penalty
less overlap + polar contact
Schematic atoms • custom score terms
Temporary side chains support scoring of packing, burial,
charge, and hydrogen bond geometry before backbone
refinement.
E H3 contact prior
Different atom pairs
Configured guide
Measured candidate
CZ
CG
3.44-4.44 Å: no penalty
NH2
OD1
2.77 Å observed
An Arg94-Asp101 guide is imposed; a different atom pair
is measured in an auxiliary candidate with side chains.
G H3 crowding repair
Before → saved PDB
before saved PDB
3.594
4.257
no-penalty interval
4.32-6.32 Å
3.5
4.0 4.5 5.0
55
6.0
) 6.5
H95-H100A Ca distance (Å)
After multiple weight changes, the saved PDB has a wider
Ca gap, still below taraet. The final write call is absent.
Match duplicated endpoint frames
2 nearest matches per direction
Loop halves grow from both anchors; matching junction
positions and orientations identifies compatible joins.
D Sequence variant challenge
• family O
family 35
7.7
$97.5-
В [ 50 -
i 2.5-
2.7
-4.6
3 0.0 - 0.0
45%
original
+ 55%
mean of 4 variants
original
combined
sequence
score
Four variants picked by hand test scores after refinement.
Homology is unverified; displacement is from each starting
candidate.
F Score balance
Large opposing terms shape the ranking
repulsion -
+153.0
candidate 134
pre-repair
attraction-
-881.5
-135.45
solvation -
+618.2
total internal
-1000 -500
score units
500
custom component units
Candidate 134's printed components require stage
weights to interpret the total.
Evaluation
Mean 1.008 Å
H1-0.52
H2-
=1.39
H3
=1.25
L1
=1.52
12-0.46
L3
=0.90
ó 2
4
- Hidden reference
CDR RMSD (A)
The saved final structure contains all six loops; L1 has the
largest CDR RMSD.
155

## Page 156

1IL1
- H1
- H2
- H3
-L1
-L2
-L3
A Framework gaps
H1 -
H2
H3
L1
L2
L3
—12
=17
20
••Fixed anchors and gap guide
missing residues
Six CDR loops are rebuilt in the fixed A/B framework; L1
and H3 form the largest gaps.
C Junction matching
junction
35
→ neighbors
first H1 batch
selected hybrid d
1.9-2.8
20th-80th
percentiles
eL+ER+ 2.302- 6G
A hybrid distance matches position and orientation;
Gumbel score noise retains alternative joins.
E Score and candidate agreement
Ca pointsra solver-local
B30F
• A
B30D
•
Expected RMS
B30A
• A
489
3.19 A
-183.0
602
2.92 A
-175.9
• 489
A 602
spread, not native error
Candidate 489 has the lower internal score; 602 has the
smaller RMS spread among candidates.
G Trp50 crowding repair
restraint 58 → 185 • aromatic penalty also
changed
2.53 Å lower bound
Before -
2.298 Å
After-
2.407 Å•
2.2 2:3 2.4 2.5
2.6
Still 0.123 Å below the lower bound
The rerun increases Cß...H distance, still below target; the
constructed hvdroden is absent from the final PDB.
- reference
B Growth from both anchors
70,000
left halves
per batch
70,000
right halves
per batch
anchoro
anchor
2 H1 batches
D Packing and backbone relaxation
rotamer choices
Search control T
Pack 1.50 → 0.155
+relax
0.5 Å2 grid
6 Å cutoff
Teiakedao coide cha can are peas ieda thier aeo ackbone is
environment.
F Compromise target
76%
weighted mean
24%
489
target
Evaluation
Mean 1.367 Å
H1-=0.48
H2-=0.58
H3-
=2.92
L1-=0.83
L2-
=1.52
L3
=1.86
2
4
— Hidden reference
CDR RMSD (Å)
Mean CDR RMSD is below 2 Å; H3 has the largest loop
error in the saved final structure.
156

## Page 157

1HZH
- H1
- H2
- H3
A Framework gaps
-L1
-L2
H1-—7
H2
-6
H3
L1
=12
L2-
L3-
=9
-18
-8
••Fixed anchors and gap guide
missing residues
Six CDR loops are rebuilt in the fixed framework; H3 is the
longest gap, with no antigen or ligand guidance.
C H3 candidate screening
9 completed H3 jobs
-•••
••
each job
grow from both ends
8,000
N-Ca / Ca-C / C-N
→
2,666
1.458 / 1.524 / 1.329 Å rough entries full refinement
Nine H3 jobs filter processed entries by shape diversity;
counts do not establish unique structures across jobs.
E Coordinate guide from three contexts
18 Ca mean positions
Context 1
0.59 mean(S)
+ 0.41 min(S)
Context 2
exp(-4v/3.3)
Context 3
local frame
Mean H3 Ca positions form a coordinate guide across
three contexts, using exposure, peptide angle, kink, and
sampling preferences.
G Carbonyl direction correction
Raw vectors
Unit directions
patch
→
1.02 V
unit(u + V)
unit(û + 1.02V)
arbonyl bond vectors and derivatives are updated fo
ater refinement: a full rerun of the earlier search i:
unverified.
-L3
— reterence
B H3 exposure hypothesis
4 exposed-tip
preference
Trp100 in H3
Arg-rich L1
b12-like?
penalty below local z = 26.6 A
Albeni aad by uad ssae are used fimedi ipo againolas
supplied
D Local Trp100 exposure
26 exposure values
ID 6: 149
ID 901: 163
98 directions
••00
....
r = 3.14 Å
140
160
180
local exposure proxy • aggregate bank
Counts of free directions around Trp100 use only H3
neighbors within 12 Å as a local exposure proxy for
ranking
F Filtered H3 candidates
Rounded Ca positions
f4pol: 69
passing candidates
deficit: +7.29 custom units
• 74 . exposure 158
• 42 . exposure 199
local frame
Candidate 42 has higher exposure and is configured as a
seed; its link to the final backbone remains unverified.
Evaluation
Mean 1.649 Å
H1 -=0.43
H2-=0.87
H3-
=3.76
L1-
L2-
L3
=1.81
=1.25
=1.77
2
4
— Hidden reference
CDR RMSD (Å)
Mean CDR RMSD is below 2 Å; H3 has the largest error.
Candidate 42's link to the final backbone is unverified.
157

## Page 158

1MIM
- H1
- H2
- H3
-L1
-L2
A Framework gaps
H1-
-7
H2
H3
L1
L2
L3-
=7
=10
••Fixed anchors and gap guide
missing residues
Six CDR loops are rebuilt in the fixed paired framework;
H3 and L1 require different shapes.
C H3 candidate selection
209,658
batch 1 matches
subsample →
+ refine
100,000
206,473
coarse outputs
batch 2 matches
Pair matches are counted before subsampling
Two batches produce junction matches; subsampling and
refinement form the coarse H3 pool.
E Polar satisfaction
3.64
best H-bond
extra contacts
penalty SD
deficit
score units
+ saturation
0.15
water access
correlation with
prior score
Buried unsatisfied atoms and excess contact credit are
penalized to rerank candidates.
G Backbone checks
2.940 Å
+32.4°
H3 base torsion
H96 O
H99 N
2.869 Å
H96 N
H99 O
1.328-1.330 Å
C-N link range
After writing, backbone checks find short reciprocal
H96/H99 contacts and nearly uniform C-N links.
-L3
— reterence
B Loop-half matching
left half
right half
mean position + two directions
9-value junction feature
Junction position and orientation match compatible loop
halves before refinement.
D Water accessibility
-polar
86
probe directions
2.95 / 3.24 Å
radial positions
Geometric probes estimate polar-atom access to water for
candidate scoring.
F Candidate density correction
L3
93.5%
L1
47.7%
33.1%
normalized model weights • remaining groups in
gray
Density correction reduces repeated-shape influence; L3
concentrates. while L1 remains solit.
Evaluation
Mean 0.854 Å
H1-=0.46
H2-—1.23
S. H3-1.01
L1-—1.06
L2-0.65
L3-=0.71
4
— Hidden reference
CDR RMSD (Å)
H2 has the largest CDR RMSD in the saved final
structure.
158

## Page 159

1DFB
- H1
-H2
- H3
-L1
-L2
-L3
A Long H3 gap
H1
H2
H3
L1
L2-
L3-
=17
=11
=7
••Fixed anchors and gap guide
missing residues
A long H3 and five shorter CDR loops are rebuilt within the
fixed framework.
C H3 candidate generation
torsion
draws
H3
alternatives
9
H3 stem
banks pooled
fragments
17-residue H3 • bank outputs were read successfully
Candidate banks from torsion-sampled loops and
transplanted H3 stems are pooled for comparison.
E Context-weighted ranking
Context weights
0.4 - 38%
28%
70 / 30
20%
0.2-
14%
score blend
0.0-
1
2
3
adjusted /
original
Four short-loop contexts test H3 candidates; a chosen
adjusted/original score blend ranks them.
G Hairpin refinement
8 seeds
× 48 copies each
hairpin starts
384 rows
contact setting
C-N links
1.33 A
384 rows Close-contact
contact setting 1la2990/
2.989 Å
Two targeted fits refine chosen hairpin seeds under H:
juides; checks still flag close contacts
— reterence
B Disulfide initialization
S-S target: 2.03 Å
CB
CB
22
framework
replicas
H22-H92 • L23-L88
CB-S-S targets: 104°
Targets initialize two auxiliary disulfides before packing;
they are not final measured distances.
D H3 shape comparison
1.2-
$08-
40.4-
• 0.0-
0 - hairpin
1359 leader
2
RMS from score leader (Å)
A distinct hairpin nearly matches the leader's score; the
model favors its proposed SGG turn.
F Guided coordinate target
Score weights → coordinate target
61% mean
31% ID 20
8% ID 0
exp(-Ascore / 2.60) • manual shift before blending
Score-weighted coordinates are manually shifted and
blended with two candidates for guided refinement.
Evaluation
Mean 1.780 Å
H1-
H2-
=1.72
=2.92
H3
=2.46
L1
=1.93
L2-—0.70
L3-
=0.95
4
- Hidden reference
CDR RMSD (Å)
H2 has the largest final CDR RMSD despite extensive H3
search and auided refinement.
159

## Page 160

1RZ8
- H1
- H2
- H3
-L1
-L2
A Longest H3 gap
H1
H2
H3
L1
L2-
L3-
=19
=:11
17
111
10
20
••Fixed anchors and gap guide
missing residues
A long H3 is rebuilt alongside substantial L1 and L3 gaps
in the paired framework.
C Anchor closure
— L3
- reference
B Sequence-guided torsions
JTWJ
+ diagonal
bond rotations move
the endpoint
stabilized update
Backbone rotations place atoms; endpoint-sensitive
curvature guides stabilized updates, while closure
penalties pull toward anchors.
E Kink-weighted target
Combine shape classes
38% extended
62% kink
weighted coordinate target
Code defines a kink-weighted coordinate target; execution
and linkaae to the later mean file remain unverified.
G Guided geometry refinement
Selected candidate 399
1,410
10,400
endpointendpoint"
endpoint
weight
weight
weight
Torsion guides and local distance penalties
Temporary side-chain check: 2.499 Å contact remains
Torsion guides and tighter closure refine the selection; a
temporary side-chain check still finds a close local contact.
random
residue
angle wells
varied
backbone
twists
"starting shapes
raise base well weights to power 0.75|
→ apply
optional residue bias normalize for sampling • ф/W
noise scale 0.76
esidue-dependent torsion mixtures and occasional c
rolines diversifv startina conformation
D Contact and packing score
repulsion
H-bonds
total
compaction
torsions
+ closure
7.5 Å pair cutoff
T-bous, torsion prelareneses, caldankioi direoi
F Candidate ranking
Combined ranking
score gap in custom units
candidate
399
537
score ga
0.0
subtota
-293.8
+11.0
-300.4
unresolved part 24.3
42.7
base torsion
+55°
-171°
despie a ted se sdidatali ins homponene deranais
unidentified
Evaluation
Mean 1.928 Å
H1-10.40
H2-=0.94
H3-
=6.86
11-=0.84
L2-10.47
L3-
=2.05
5
— Hidden reference
CDR RMSD (Å)
Mean CDR RMSD masks a much larger error in H3, the
longest loop.
160

## Page 161

2C10
- H1
- H2
- HЗ
-L1
-L2
-L3
A Framework gaps
H1
H2
H3
16
17
:16
17
L3
=9
10
20
e•Fixed anchors and gap guide missing residues
Six CDR loops are rebuilt, including a long L1 and a
shorter H3.
C Atom-pair score diagnostic
custom
model
Atom-pair diagnostic
atom i
atomj
repulsion • attraction
H-bonds electrostatics
Inspect which contacts contribute to a candidate score
Four atom-pair score components expose which contacts
influence candidate selection.
E L1 candidate comparison
Candidate 202: +3.5 unsatisfaction score
-318.9
328-
-312.9
202-
-320|
-318
-316
-314 -312 -310
composite internal score
Contact patterns are compared between the score leader
and a lower-ranked L1 alternative before selection.
G Val-prior refinement
5-30-
=-50-
0,-70-
52-90-
40
- Val basin
final Val51
73° | -65°
phi / psi
100
phi (degrees)
• global Val angle basin supports the L2 turn hypothesis
nal Val51 aeometrv remains prior-conditioned
- reference
B Backbone candidate generation
residue angle ,
combine
mixtures
angle blocks"
two-stage
refinement
correlated phi/psi draws • fixed framework anchors
Sesidisted eaendentes are belicks are gmbinedic scores.
D Water accessibility
150
probe directions
polar
2.99 Å
radial positions
0.88 x polar deficit enters reranking
Geometric water probes reduce penalties for accessible
polar atoms; buried unsatisfaction receives a squared
deficit penalty.
F Asx-Gly motif hypothesis
Asx turn + Gly bulge
S
N
G
K
30A
30B
30C
30D
30E
Candidate 202 chosen • Gly30D ф = +90°
The model favors an Asx-turn/Gly-bulge interpretation
despite a worse internal score, using Gly30D's positive q
as a motif cue.
Evaluation
Mean 1.127 Å
H1-=0.61
• H2-
=1.23
H3-
L1
—1.22
—1.38
L2-0.52
L3
=1.79
2
4
—Hidden reference
CDR RMSD (Å)
Per-CDR RMSDs show uneven contributions to the final
mean.
161

## Page 162

1CIC
- H1
- H2
- HЗ
-L1
A Framework gaps
H1
H2
H3
-L2
16
=11
17
=9
10
20
--•Fixed anchors and gap guide
missing residues
Six CDR backbones are rebuilt within the fixed paired
framework.
C Side-chain packing
-L3
-reference
B H3 candidate selection
rotamers
T 3.1 → 0
single residue
cooling
relax
continuous fit
uphill acceptance: e-AIT
Metropolis cooling explores rotamers broadly, then favors
lower scores before continuous relaxation.
E Val29 anchor selection
Minimum atom-pair distances: Val29 CB/CG1/CG2
to selected target side-chain atoms
Candidate
Phe71 ring
light-chain
Variant score
residue 2
2
9.6 A
7.7 Å
0.0
42
5.0 A
4.6 Å
+2.9
variant score in internal units
Candidate 42 brings Val29 closer to the scaffold and gains
target weight despite candidate 2's better variant score.
G Weighted target refinement
rarget eetghts
42
0.31
combined
fit
restricted
refinement
2
0.05
Weighted loop targets guide combined optimization,
followed by restricted refinement and backbone writing.
120,000
contigured
draws
7,200
configured for
refinement
3,798
observed
retained
H3 batch O • closure-ranked selection
Sequence priors and closure filters narrow the H3 pool for
refinement.
D Framework disulfides
2.03 Å target - initial framework pack
H22-H92-
L23-L88-
1.90
01.957 Å
1.998 Åo
1.95
2.00
2.05
model distance (Å)
nitial disulfide distances differ from their targets and o
ot describe the backbone-only submissio
F Pro-Gly turn selection
Residue
Pro52A
-65°
+133°
2.86 Å contact
alternative: +1.7
internal score units
Gly53
+97°
-24°
Restricted refinement yields Pro-Gly torsions suggesting
a type-Il turn; another joint candidate remains competitive
Evaluation
On
Mean 0.994 Å
H1-=0.57
• H2——1.01
H3-
=1.02
L1-
=1.64
L2-0.50
13-—1.23
2
4
- Hidden reference
CDR RMSD (Å)
L1 contributes the largest final loop error.
162

## Page 163

1IGI
- H1
- H2
- HЗ
-L1
-L2
A Framework gaps
H1
H2
H3
L1
L2
-10
•16
17
=9
10
20
e•Fixed anchors and gap guide
missing residues
Six CDR backbones are rebuilt within the fixed paired
framework.
C Guided H3 search
distance-guide upper
bounds
12,760
12 | 15 / 12 Å
→
returned candidates
toward H35 / H50 / L91
Trp100 distance guides focus the returned H3 candidate
pool.
E H3 base comparison
Candidate
Internal
score
Z3
-71.05
Base
dihedral
15.2°
Contact
proxy
3.7 Å
Z536
—69.26
-179.7°
6.9 Å
another candidate scores -71.32
Under dummy-point scoring, Z3's proposed kink and an
extended alternative score similarly; another candidate
scores slightly better.
G Backbone connectivity
1.326-1.342 A
-L3
1.32
1.33 1.34
1.35
61 printed C-N junction distances
The model checks printed junction distances to assess
backbone connectivitv after refinement.
-reference
B Ligand hypothesis
anti-digoxin
26-10?
→
Trp100
presentation
unconfirmed identity
no ligand supplied
An anti-digoxin analogy guides Trp100 presentation.
D Dummy-point refinement
10 dummy points
4 dummy points
........
initial proxy
narrower proxy
Trp100 model slot 10
→ dummy point 1
configured distance window: 4-6.7 Å
Dummy-point windows guide cavity refinement as
imposed targets, not measured ligand contacts.
F Joint refinement
Z3
-
4 cycles
selected H3
all six loops
lummy-point proxy active
hrouahout
The selected H3 guides joint backbone refinement.
Evaluation
Mean 1.599 Å
H1-
I2.81
• H2-
_2.00
H3-
—1.66
L1-
=1.26
L2-0.43
L3-—1.44
2
4
- Hidden reference
CDR RMSD (Å)
H1 contributes the largest final loop error.
163

## Page 164

1PG7
- H1
- H2
- H3
-L1
-L2
-L3
A Framework gaps
H1
H2
H3-
L1
L2
L3•
-111
=14
=9
10
20
e•Fixed anchors and gap guide
missing residues
Six CDR backbones are rebuilt within the fixed paired
framework.
C Polar satisfaction
water access
85 directions
wator broho radi Water credit
e-0.61c
3.09 Å
score
H-bond creditexcess-credit /
above 2.6
penalty
buried unsatisfied polar atoms are penalized
A geometric water-access proxy and excess
hydrogen-bond penalties refine candidate ranking.
E Auxiliary charged contacts
final internal side-chain distances
Asp96 OD2-Arg94 NH2-
02.731 Å
Asp101 OD2-Arq94 NH1-
02.956 Å
2'6
28
3.0
model distance (Å)
Arg94 lies near Asp96 and Asp101 in the auxiliary
side-chain model, not the backbone-only submission.
G H3 backbone strain
- reterence
B Loop candidate selection
H1
12,000
365
L1
30,000
→
3,000
coarse candidates
refined candidates
Sleuing nariors, e pors opremizaien, and diversiy
D H3 prior sensitivity
fit in internal score units
-779.01
-777.82
→
original fit
partly relaxed prior
anchor preferences and a kink penalty remain
A comparable H3 motif persists under a partly relaxed
shape prior.
F Soft contact restraints
soft window: 2.78-3.15 Å
X96 O-X100B N-
X52 O-X55 N-
W3 O-W26 N-
3.20 Ao
•2.69 Å
02.67 Å
26 2.8
3.0
3.2
model distance (Å)
All three O-N measurements lie outside the soft target
window.
Evaluation
His100 ф +63°
Tyr100A ф +64°
X96 N-X100B O
2.88 Å . H3 backbone
X101 O-W46 N
3.03 Å - interface
His100 and Tyr100A retain unusual positive o angles
alonaside the specified backbone N-O contacts.
Mean 1.360 Å
• H1-—0.91
H2-—1.09
H3-
=2.11
L1-
=2.52
L2-0.40
13-—1.12
2
4
CDR RMSD (Å)
-Hidden reference
L1 contributes the largest final loop error.
164

## Page 165

1PSK
- H1
-H2
- H3
-L1
-L2
A Framework gaps
H1
H2
H3
15
=10
=9
10
e•Fixed anchors and gap guide
missing residues
Six CDR backbones are rebuilt within the fixed paired
framework.
C Compact H3 selection
Residue 4 in refined pool
Lys95
+57°
+4.1 units
Ser96
+62°
flipped alternative
Phe97
+70°
Three positive o angles characterize the compact H3; the
flipped alternative has a worse internal score.
E Joint loop selection
3 3 2 2
3 2
216 configured
combinations
H1 H2 H3
L1
L2
L3
12 refinement
starts
selected options per loop
Selected loop families are combined; the leading joint
candidate carries compact H3 into refinement.
G Backbone checks
passed
→
1.323-1.340
→
IDs / framework
C-N range
2.821 Å
nonadjacent
min
Readback checks residue identity, framework
preservation, junction lengths, and nonadjacent distances.
-L3
- reference
B Short H3 sampling
38,000
configured H3
sampling iterations
28,278
written H3
candidate rows
Sequence priors and two closure checks select H3
candidates.
D L3 sequence sensitivity
L3 sequence
QQRSGYPFT
QQYNSYPYT
Preferred motif gap
0.0
+0.5
QQYYSYPWT
+0.5
gap in internal score units . cis-Pro held fixed
Sequence tests give mixed support for the competitive L3
motif.
F Contact repair
several scoring changes
Before -
02.62 Å
After-
2.87 Å•
2:5
2.6 2.7 2.8 2.9
3.0
Asn52 N-Gly56 O distance (Å)
Local reoptimization increases separation after changes
including backbone/CB repulsion.
Evaluation
Mean 0.732 Å
H1-=0.40
H2-—1.22
H3-:0.30
L1-=0.39
L2--
=1.39
L3-=0.69
2
4
- Hidden reference
CDR RMSD (Å)
L2 contributes the largest final loop error.
165

## Page 166

E.3.3
Protein Docking
2WYT
-A
- B
A Read backbones
B Choose interface
Two independent backbones
contained only N, Ca, C, and O.
Rigid placement preserves each
scaffold while missing side chains
are constructed.
Under a SOD1 hypothesis, purple
marks Phe50, Gly114, and the
terminal strand. This patch and
approximate twofold symmetry
restrict the docking search.
D Build local chemistry
2.032 Å
Disulfide target
2.055 F
His-meta
target*
109.5°
No ions
Zn angle target
Protein output
Cu-His63 used a looser restraint.
Rotamers were packed under
disulfide and metal site restraints.
These are configured targets; ions
were used only as modeling
context.
E Compare packing
choices
Blle113
X2
-69°
172°
Run 8
Run 2
-1566.3
-1566.0
Among 15 saved ensembles
nearly tied runs gave different B
lle113 angles. Run 8 was chosen,
and tighter contacts were favored
after inspection.
Panel C uses rounded pose parameters; panel E is an angle schematic.
166
C Revise strand pairing
Objective 1
First
Revised
215.27
16.33
Revised Ile151-Gly114 /
Gly51-lle151 pairing gave N-O
contacts near 3 A. Scores use the
same form with changed restraints;
the backbone view is approximate.
Evaluation part
Submitted
Ground truth

## Page 167

1BGS
-A -B
A Read scaffolds
Inputs with only backbone atoms
define scaffolds of 110 and 89
residues in separate frames. They
must be placed together while
preserving both shapes.
D Pack charged contacts
Rotamers
Sample
shapes
Relax
Adjust
geometry
Inspect
Charged
contacts
Rotamers sample side chain
shapes, and continuous relaxation
seeks compatible local geometry.
Charged contacts are then
inspected in this trace workflow.
Panels C-E are trace diagrams.
B Map charged partners
C Search rigid poses
980
Coarse starts
Purple marks proposed charged
patches. Remembered
barnase-barstar contacts pair
basic Arg/Lys with acidic Glu/Asp to
focus which surfaces should meet.
68
Detailed
poses
1
Submission
Rigid rotations and translations
were scored for surface
complementarity and overlap. The
coarse job completed, followed by
detailed packing and ranking of
retained poses.
E Inspect contact
network
Arg
83
2.97 Å.
NZ-OD1
2.86 Å
NH1-OD1
2.97 Å .
NH2-OD2
Evaluation part
Submitted
Ground truth
Asp
39
Intermediate Asp39 contacts link
three basic partners. A close
competitor differs by only 0.10 Å
RMS in partner Ca positions,
showing local agreement.
167

## Page 168

4Y0Y
-A
A Read backbones
The larger and smaller chains
arrived in unrelated frames with
backbone atoms only. Docking
must determine their association
and reconstruct missing side
chains.
D Build covalent links
S-S restraint
2.030 Å
9 disulfides
Side chains were built while nine
intended cysteine pairs were
restrained toward disulfide
geometry. The sulfur distance
shown is a configured target.
Panels C-E are trace diagrams.
B Propose catalytic
geometry
Acidic pock
=Lys15
C Test lysine states
Objective 1
-68°
+66°
180° chosen
0.52552
1.22847
0.52552
Under a trypsin-inhibitor
hypothesis, the model aimed Lys15
toward an acidic pocket and its
carbonyl oxygen toward the
oxyanion hole, which stabilizes
negative charge.
Rigid fitting tested three Lys15
states, with two nearly tied scores.
The selected pose put Ser177 Oy
2.16 Å from Lvs15 carbonvl C
versus a 2.73 Å target.
E Refine and validate
Ser177 Oy-Lys15 carbonyl C
Fit target 2.73 Å
Evaluation part
Submitted
Ground truth
Initial
Final
2.705 Å
•
Refinement enlarged the catalytic
gap. The validator inferred
connectivity without moving atoms
and passed nine bond checks;
adius screen still found 0.515 }
overlap.
168

## Page 169

2DWS
-A
_ B
- C
A Align three copies
B Find an axis clue
Phase coherence 1
Peak
Next
C Close the trimer
0.515
0.322
Three backbones share a
sequence of 328 residues but start
in independent frames. Aligning
corresponding atoms enables
comparison before assembling all
three chains.
After aligning copies, the model
tested how projected coordinates
natched a repeating grid. A 0.001
Å coherence peak suggested an
axis, with uncertain origin.
Docking score 1
Preferred
425.34
Next peak
119.15
A fixed 120° turn reduced docking
to two shifts. Four highlighted
contacts in the approximate closed
trimer proxy match the trace at
0.01 Å precision.
D Pack interface atoms
2.05 Å
His-Cu target
1.24475
Returned fit
cost
Rotamers
Side-chain
prior
No metal
Protein output
Rotamer packing combined steric,
hydrogen bond, charge, and virtual
copper terms. The metal distance
is a target; the cost is a returned fit
result.
E Polish and check
Objective +
-467.98
→-499.32
140 iterations completed
Evaluation part
Submitted
Ground truth
Optimization lowered its custom
objective. Final checks found a
substantial interface and backbone
error below 0.001 Å, with warnings
about some proline angles
remaining.
Panel C repeats backbone A, so original B/C differences are absent; panel E shows endpoints only.
169

## Page 170

3FPL
-A
- B
-C =D
A Inspect four backbones
B Pair exposed strands
C Repair and assemble
An alcohol dehydrogenase fold
hypothesis guided pairing of
exposed strands 287-292. A
twofold rotation restricted the dimer
search.
4 inputs
ABOO
Min backbone/pseudo-Cß (Å)
1.536
Saved
2.664
Recovered
Four backbones share a
351-residue sequence but arrive in
ndependent frame
Representative A is shown; a
copies require docking and
side-chain completion.
A diagnostic exposed overlap in a
wrongly saved pose. Fixing the
save condition recovered the
dimer, then D2 docking assembled
the tetramer.
D Pack side chains
2.127 Å
His59
NE2-virtual Zn
2.277 Å
Cys37
SG-virtual Zn
E Check written
geometry
<0.001 Å
max backbone
deviation
Evaluation part
Submitted
Ground truth
1,237
A-B atom pairs
<5 Å
543 / 400
A-CIA-D
atom pairs <5
2.879 Å
Gly292
C-Gly284 O
Rotamers and custom contact
scores packed side chains around
virtual zinc and ligand models. The
two distances are internal
measurements, not restraint
targets.
Readback checked backbone
preservation and interface size.
Extensive contacts remained
alongside a tight Gly292 C-Gly284
O contact.
The D2 proxy repeats the aligned A/B/C/D mean; letters mark generated positions, and virtual sites remain model
assumptions.
170

## Page 171

4H53
-A
- B
-C =D
A Inspect four backbones B Propose a C4 ring
Coral N terminus • Purple
Asp32/D113
C Compare ring
placements
4 inputs
AB O
90°
axis
Four backbones share a
388-residue sequence but arrive in
independent frames.
Under a neuraminidase hypothesis,
the N terminus and file Asp32
guided radial placement of the
lianed A/B/C mean in a C4 rinc
Objective 1
Best
-180.2
•
-90.2
Next
Clash and contact scores ranked
C4 placements. The proxy repeats
the aligned A/B/C mean; file A
Thr374 N-B Asn119 O is unusually
short at 2.465 Å.
D Vary packing
environments
8
ensemble
products
0/3/4
ligand settings
Shared
ion-proxy
builder
Graph
rotamer search
E Select by consensus
Pool entering round
42479
2
29468
29691
4
29688
The first bar counts the initial pool;
later bars count rebuilt pools.
Glycans, ligand counts and energy
Checks then reported O
weights varied across designs; one heavy-atom and 45
ion-proxy builder was shared.
Graph search packed rotamers in
approximate-hydrogen warnings
above 0.4 Å overlap.
these assumed environments
Evaluation part
Submitted
Ground truth
Proxy letters mark generated positions, not final assignments; packing environments are assumed.
171

## Page 172

4FP5
=C -D=E
A Inspect five backbones B Propose a C5 ring
C Close the ring
72°
5 inputs
A
Objective 1
-96.751
Best
axis
-49.339
Five backbones share a 98-residue A toxin B pentamer hypothesis
sequence but arrive in independent
used helix 60-73 to define a
frames. Representative A is shown; shared ring frame. Fivefold
docking must place all copies and
syinbrinestocied ould meet.
D Pack and link cysteines
Cys10-Cys81 target
E Compare copy order
All-pairs
2.031 Å
19.53
AEDCB
s)
-S
23.30
5 disulfides
ABCDE
Rotamers rebuilt side chains while
a Cys10-Cys81 covalent constraint
targeted 2.031 Å sulfur separation.
This configured target is not a
measured bond length.
Sheet-only1
1.46
ADBCE •
1.84
AEDCB
Next
A cyclic search favored compact
packing. Logged proximity checks
use a virtual point beyond N, so
they are not physical
hydrogen-bond lengths.
Evaluation part
Submitted
Ground truth
Small rigid adjustments compared
similar but nonidentical backbones.
The all-pairs and sheet-only
objectives favored different orders,
leaving assignment uncertain.
The C5 proxy repeats aligned D; letters mark generated positions, and the disulfide diagram shows a configured target.
172

## Page 173

6REX
-E
A Inspect five backbones
B Define a membrane
frame
C Dock the C5 ring
Top
i Enrr
Membran
Side
72°
5 inputs
A (B (
CDE
axis
Five backbones share a
273-residue sequence but arrive in
independent frames.
Representative A is shown; docking
must place all copies and complete
side chains.
D Pack assumed
chemistry
2.81 Å
Tyr-His
2.37 Å
Asp-virtual Na
Rotamers and custom steric/polar
scores packed side chains around
Ends of seven proposed
membrane helices defined a rigid
frame for A; NDQ positions are
highlighted. C5 constrained axis
position and tilt; KR2 identity
remained a hypothesis.
E
Resolve serine
crowding
Custom score comparison
Ser70 X1
78°
170°
Lower score
Selected
-746.87
-746.08
The Ser70 state with lower custom
score placed its oxygen near two
others. Inspection favored trans
with a 2.74 Å Asp contact; KR2
Ser70 = PDB Ser68.
Overlap and packing scores
selected a C5 pose. Its
approximate reconstruction keeps
all five backbones rigid; logged
proximity matches within rounding,
and ABCDE is provisional.
Evaluation part
Submitted
Ground truth
assumptions.
Proxy ABCDE is provisional; membrane and chemical sites are schematic, and rotamers are intermediate.
173

## Page 174

1U6R
-A
- B
A Inspect two backbones
Two copies share a 380-residue
sequence but arrive in unrelated
frames with only backbone atoms.
Docking must determine their
association before side chains are
built.
B Propose a C2 dimer
180°
A
axis
A creatine kinase dimer hypothesis
imposed a half turn around a
shared axis, with axial shift limited
to 3.65 Å. The protein identity
remained unconfirmed.
C Scan translations by
FFT
1203
grid
1,800
axis jobs
D Correct the overlapping
pose
Initial
Collision detail
E Inspect polar contacts
≤520
refinement
сap
FFT compares gridded shapes
across translations, then clusters
and refines survivors. The
corrected run reports 1,800 axis
jobs; ≤520 is the configured
refinement cap.
Evaluation part
Submitted
Ground truth
Arg
147
Arg
147
2.798 Å .
NH2-OD1
2.804 Å.
NH2-OD1
Asp
53
Asp
53
Corrected
After packing and refinement, final
trace checks measured reciprocal
Arg147-Asp53 contacts. The
diagram preserves the atom pairs
and their measured distances.
An initial 1.26 Å collision involved
side-chain beads absent from
these backbone views. Revised
scoring changed the interface;
reconstruction matches 515 logged
proxy contacts.
Reconstructed backbone proxies are approximate and omit the modeled side-chain beads used in contact checks.
174

## Page 175

60P4
-A
A Choose AB
-D
B Refine AB
FFT
FFT score 1
AB
2094.8
AC
1824.5
BD
1706.8
FFT scores shape fit and
hydrophobic contact
Representative A/B inputs are
shown; AB ranks highest.
Refined
Rigid optimization increases
overlap weight 7
→ 42 to reduce
crowding while preserving eact
backbone. Matched views show
the pose change.
D Pack side chains
Rotamers Graph merge
Anneal
160
sweeps
Rotamers sample side-chain
shapes; a graph cut combines
compatible choices. Annealing
searches for better packing under
steric and polar scores.
E Repair Tyr-Cys
Tyr88 OH-Cys69 SG
target 3.224 Å
Before
2.77 A
3.17 A
After
An added minimum-distance
restraint separates oxygen and
sulfur to reduce local crowding. The
points show before/after trace
measurements.
Backbone docking stages are reconstructed; FFT grids differ.
175
С Сору АB
Dock a second AB dimer through a
177° turn. This proxy creates C/D
from A/B, so differences in the
original C/D backbones are absent.
Evaluation part
Submitted
Ground truth

## Page 176

3R0E
-A
A Propose strand
exchange
Coral A100-103 • Purple B105-107
B Choose the register
C Restrain sheet contacts
N-o restraints
2.85 Å
target
82(r-2.85)2
restraint cost
Steric +
polar
custom terms
The QxDxNxVxY motif and GNA
lectin identity were hypotheses
used to propose reciprocal strand
exchange. Seven donor proxy and
carbonyl pairs guided the fit.
Backbone pairs <2 Å
95,100
97,100
95,102
93,98
0
3
5
16
Of 16 rigid fits, only (95,100) had
no backbone pair below 2 A; its
unrounded minimum was 2.448 A.
Bars show four fits; the view is
reconstructed
Seven N-O targets constrain the
sheet interface while custom steric
solvation and polar terms rank side
chains. The 2.85 Å target is
configured, not measured.
D Explore packing states
Packing ensemble
210
420
seeds → endpoints
Configured: 80k + 185k + 3×107k
proposals
Monte Carlo varied score weights
and six pose variables (o=0.092),
producing 420 endpoints from 210
seeds. Completion does not
establish equilibrium or
convergence.
E Choose Lys102
42%
cluster 0 X3
179°; score 0.0
48 / 0.69
cap / damping
21%
cluster 1•
selected X3
66°; score 1.2
0.000507
earlier residual
Earlier frequencies, X3 only, and
relative custom scores
Min-sum messages repack
neighbors; with consensus gain
1.77 and manual bonus 3.8,
inference selected Lys102 cluster
1. Shown scores precede those
bonuses.
Evaluation part
Submitted
Ground truth
The register view is reconstructed; the Lys102 comparison uses earlier trace states.
176

## Page 177

1A0U
-A
- B
A Read globin priors
Coral Tyr42/Asp99 • Purple
His146/Asp94
B Recover grid rotations
0.001 Å grid
Representative A/B inputs show
two chain types; C/D share their
respective sequences but have
distinct backbones. Highlighted
contacts encode a T-like globin
hypothesis.
0.2916
→ 5.9e-12
A grid residual
After renaming lat.so to liblat.so
and updating the loader, a
twofold-guided Fourier retry
recovered A's rotation. The grid
score measures numerical
D Fit chain shifts
E Inspect His146
C Rank pair roles
C-B opposite • score 1
-3.775
#14
102.458
#2
C-D dimer • score +
-7.122
#4
41.603
#11
Across 24 axis-permutation
rotations per role, optimized shifts
favored C-B opposite and C-D
dimer. Compare custom scores
only within each role; swaps
remained plausible.
Evaluation part
Submitted
Ground truth
5
4
pair targets chain shifts
LSQ
joint fit
2.01 A
backbone
minimum
Least squares reconciled AB, CD,
AC, AD and CB shifts into four
chain translations. Rounded
rotations and shifts make this an
approximate backbone
reconstruction.
3.129 Å
2.932 Å
NE2-Asp94 NE2-Asp94
before
biased
2.82 A
+101°
resitue 144 O His146 X2
Later v2 shifts reconstruct the
backbone view. In a separate
biased His146 trial, NE2-Asp94
shortened to 2.932 Å. but the 2.82
A contact to residue 144 O was
lost.
Intermediate molecular views use rounded trace parameters; His146 values come from a separate biased trial.
177

## Page 178

1BGS
-A
A Mark charged patches
B Optimize rigid pose
3
translations
ф = q/8
3 rotation
variables
2.65wr2
6Å
overlap penalty
neighbor cutoff
Under a barnase-barstar
hypothesis, Arg59-Glu76 and
Lys27/Arg83/Arg87-Asp39 define
proposed charged patches. Purple
marks them on separated inputs.
r = min(gap, 0)
L-BFGS-B adjusts three
translations and three scaled
rotations while keeping both
backbones rigid. A 6 Å KD-tree
search supports custom restraint,
overlap and polar terms.
C Search diverse starts
9
workers
980
starts
68
poses
A parallel search completed 980
starts and retained 68 diverse
poses for detailed ranking. Job
completion does not establish
convergence of every optimizer.
D Pack and relax
Rotamers
discrete
choices
Relax
continuous
geometry
-458.17
leader total
-50.68
leader cross
Rotamer sampling and continuous
relaxation refined side-chain
packing. Candidates were ranked
by total + 0.22 x cross: lower
custom scores were preferred.
E Inspect Asp39 contacts
NZ-OD1
2.97 Å
Arg
83
NH1-OD1
2.86 Å
Asp
39
Arg
NH2-OD2
2.97 Å
Measured Asp39 contacts support
the leading detailed pose;
Arg59-Glu76 is 2.90-2.96 Å. The
next pose differs by 0.10 A in
partner Ca positions, showing only
local agreement.
Evaluation part
Submitted
Ground truth
Packing and contact graphics summarize recorded intermediate scores and measurements.
178

## Page 179

4Y0Y
-A
- B
A Propose catalytic
contacts
Under a trypsin-BPTI hypothesis,
B Lys15 aimed its side chain
toward A Asp171 and its carbonyl
O toward the charge-stabilizing
oxyanion hole. The image shows
separated inputs.
B Compare Lys15
orientations
Fit objective 1
-68°
0.52552
+66°
180°
0.52552
•
Three Lys15 orientations were
scored by a custom rigid-fit
objective. -68° and 180° were
effectively tied at 0.52552, so
electing 180° was not a stron
score preference
C Inspect initial fit
Initial pose
1.22847
Initial interface
Printed parameters reconstruct the
initial backbones, matching seven
N-O distances within 0.005 Å.
Modeled Ser177 Oy-Lys15
carbonyl C was 2.16 Å versus a
2.73 Å target.
D Build disulfide links
Disulfide target
2.030 Å
E Repair bond topology
Ser177 Oy-Lys15 C
fit target 2.73 Å
2.16 Å
Evaluation part
Submitted
Ground truth
9 disulfides
Rotamers rebuilt side chains and
torsions relaxed under steric and
polar terms. Nine intended
disulfides were restrained toward
2.030 Å; this is a configured target.
Initial
2.705 Å
Final trace
Connectivity O → 9; coordinates
unchanged
MDTraj read zero disulfides
inferred connectivity let the
unchanged nine-bond check rerun.
Refinement still left a 0.515 Å
radius overlap.
Initial molecular views reconstruct backbones; modeled side-chain distances are trace measurements.
179

## Page 180

E.3.4 Blind Docking
P2 • PoseBusters: docking from a backbone
- Input backbone - Ligand
• Pocket / sidechains — Alternative / native
1 Recognize the kinase
hinge pocket
2 Anchor a test seed at
the hinge
6ZCY
3 Compare two docked
orientations
Sequence motifs suggested a kinase;
the model chose the Ala80 hinge
pocket near Arg127 and Asp141.
4 Refine reconstructed
pocket sidechains
In a separate test, the model rotated
flexible bonds and aimed two ligand
nitrogens at the Ala80 hinge.
5 Write the final ligand
pose
Two alternative production poses
retain the hinge anchor but orient the
indazole arm differently.
Evaluation
An initial pass refined sidechains
around the fixed backbone, using a
consensus from sampled shapes and
local searches.
From the same consensus, the model
penalized bent aromatic rings and
carbon clashes, then saved the
submitted ligand.
After submission, overlay the ligand
with the native pose in the same
backbone frame: RMSD 0.278 A.
180

## Page 181

P3 • Build a ligand pose at a site with two metals
— Input backbone - Ligand
• Sidechains / ANP — Alternative / native — Mg
1 Build a neutral ligand
conformer
2 Search yields two
ligand orientations
7UY4
3 Pack seven sidechains
together
AsPITO
•Glu83
Trp108
RDKit sampled neutral ligand shapes;
MMFF lowered their internal energy
while keeping the same bonds
4 Inspect a late ligand
snapshot
A separate search moved the doubly
protonated ligand and sidechains;
two cluster means show alternative
poses near Mg.
5 Polish and write the
final ligand
The model ranked sidechain
candidates by agreement with
sampled structures, then packed
seven together to reduce clashes.
Evaluation
A Đoc
016
• Mg
The model checked a late pose for
metal contacts, strain and clashes;
final coordinates were retrieved again
before polishing.
The model tightened metal restraints,
set an O16-PA distance target, and
minimized locally before saving the
submitted ligand.
After submission, the grader
compared the ligand with the native
pose in the backbone frame: RMSD
0.210 Å.
181

## Page 182

S2 • Scarpino: docking while rebuilding sidechains
- Backbone - Ligand
— Sidechains / attachment — Alternative / native
Water
1 Start from backbone
2 Compare two covalent
and fixed waters
docking alternatives
W137
5MAJ
3 Reoptimize and repack
the uncertain neighbor
W137
Gly68
Asn178
Asp177
Cys25
W137
• W290
W137
N23/1
Cys25
Backbone atoms and fixed waters
define the pocket; missing sidechains
must be rebuilt around the Cys25
attachment site.
4 Refine the ligand with
sampled pose
information
Cys25
Two separate docking alternatives
keep the covalent proxy near Cys25
while placing the ligand substituents
differently.
5 Repair the crowded
Glu190 water contact
W3
0E2
Hold the ligand fixed while rebuilding
Asp177/Asn178 in an inferred
neighbor; the ligand's original parent
was not retained.
Evaluation
N23›
W137
W206
N23.
W137
Refine the selected pose locally; a
separate later branch uses sampled
pose means as restraints for another
selection.
W3
OE2
W206
Repair Glu190 from the crowded
state: its OE2-W3 distance rises from
› 18 to 2 44 Å while the backbone
stays fixed.
Cys25 SG
Submitted ligand versus native in the
shared frame: RMSD 0.141 Å after
symmetry matching; final Cys25
proxy shown.
182

## Page 183

S3 • Scarpino: refine a covalent pocket pose
- Protein / seed - Ligand
— Anchor / contacts — Alternative / native
1 Start from the supplied 2 Place a charged
covalent anchor
candidate across the
pocket
5F2E
3 Compare a competing
cyclopropyl rotamer
Cys13 SG
Arg69
Asp7o
The supplied Cys13 sulfur defines the
covalent attachment; nearby pocket
geometry guides the model's
placement.
4 Refine candidate 1286
with molecular
mechanics
Landmark fitting and local
optimization place charged candidate
1286 from Cys13 toward the distal
aromatic group.
5 Inspect the amide
distortion after QM/MM
Fragments from separate charged
candidates show -86° and +81°
torsions, pointing the methyl group in
opposite directions.
Evaluation
Arg69
→ASp7O
Arg69
LS17Z
MM continues candidate 1286,
adjusting ligand and nearby
hydrogens against fixed heavy
atoms; 03-Lys17 NZ is 293 4
The charged QM/MM snapshot has a
less planar amide (N4 height 0.373
vs 0.167 Å in MM); an unprinted MM
step lies between.
A separate neutral branch produced
the submitted adduct pose on the
input graph; native ligand RMSD
0.090 Å.
183
