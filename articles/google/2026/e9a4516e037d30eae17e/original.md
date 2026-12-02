# Accurate Scientific Dataset Curation with Gemini

Source: https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_accurate_scientific_dataset_curation_with_gemini.pdf

## Page 1

2026-12-01



Accurate Scientific Dataset Curation with Gemini
Lindsay Willmore1,*,† , Elias Hariz1,* , Silu Tang1,* , Anoushka Mazumdar1,* , Elisa Lai H. Wong1,* , Mouad
Naciri1 , Karl Kremling1 , Nigel Leung1 , Abi Ramanan1 , Sailesh Pati2 , Sam Blackwell1 , James King1 , Taylor
Applebaum1 , Eranga M. Wimalasiri3 , Asha S. Karunaratne3 , Nirmana S. Fernando3 , Dakshini Maveesha3 ,
Binudi Bandara3 , Nimesha K. Jinasena3 , Sean Mayes4 and Pushmeet Kohli1
1 Google DeepMind, 2 Google, 3 Sabaragamuwa University of Sri Lanka, 4 University of Nottingham, * Equal contribution,
† Corresponding author: lwillmore@google.com




Empirical knowledge across the sciences remains fragmented across unstructured publications, tables,
and supplementary files, requiring slow manual curation to assemble into analysis-ready datasets with
the high recall, strict schema adherence, and source grounding that scientific applications demand. Here,
we introduce dataset-curator, a skill bundle and interactive table viewer within Google’s Antigravity
agentic platform that guides researchers through literature discovery, schema specification, document
and supplement parsing, and provenance verification. Across 12 manually curated benchmarks spanning
the natural, physical, and social sciences, multi-paper batch curation accuracy increases nearly five-fold
from Gemini 3.5 Flash to Gemini 4 Carbon, while Gemini 4 Neon delivers high accuracy at a fraction
of the cost. Finally, we demonstrate end-to-end utility by combining cross-species literature curation
with comparative genomics to prioritize candidate genes for reducing cooking time in the underutilized
crop Bambara groundnut (Vigna subterranea), illustrating how integrating curation directly within an
agentic analysis environment accelerates scientific discovery.


1. Introduction
Scientific progress relies on grounding new research in prior discoveries and documented facts,
information that is often scattered across vast bodies of scientific and patent literature. Historically,
expert scientists have spent days reading through and collating relevant information and meta-analyses
from papers, 1–6 but it is now possible to automate and massively accelerate this task with the power
of large language models (LLMs). 7–13
    Agentic (LLM-based) systems such as Google Antigravity, 14 Claude Code, 15 Codex, 16,17 and
others 18,19 allow users the flexibility to interactively guide agents in any work that can be done on their
local or remote compute environments. This paradigm has transformed knowledge work and language-
model-assisted coding. 20–24 Specific platforms for scientific literature search and organization are also
multiplying and gaining popularity 25–29 ; however, other than Claude Science, 30 these are separate
tools and not typically fully integrated with access to users’ files, terminals, and browsers as Antigravity
is. This access allows for enhanced information retrieval and analysis for generating and then using
clean and complete datasets.
   Here, we present the dataset-curator skill bundle (Figure 1), which represents a set of scripts
and skills to facilitate collecting and harmonizing data directly within Google’s agentic platform
Antigravity, bringing the critical task of scientific document grounding to platforms where agent-
accelerated work takes place. Skills are plain-text instruction files that LLMs browse after each user
request. 31 If determined to be relevant, instructions may then be read and followed.
    While interactive skills help structure queries, parse heterogeneous supplementary files, and
surface source-linked provenance (to prove lack of hallucinations), relying on agentic curation for
downstream science also requires understanding how faithfully current models reproduce expert-
curated datasets. Scientific data curation, even more so than summarization and synthesis tasks,

Corresponding author(s): lwillmore@google.com
© 2026 Google. All rights reserved

## Page 2

Accurate Scientific Dataset Curation with Gemini




Figure 1 | High-level overview of the dataset-curator skill workflow, spanning query formulation,
schema definition, paper retrieval and decomposition, structured extraction, and deterministic prove-
nance verification.


demands accuracy—high recall as well as precision. Scientific data is typically quantitative or
categorical, allowing us to programmatically measure the quality of agentic systems at reproducing
existing manually curated datasets. There is no need for language model auto-raters, which may
have unreliable or inconsistent scoring behavior. We report performance in terms of precision, recall,
and F1 on key fields that can be precisely (within a small tolerance) matched to the ground truth
curation. This could include exact protein sequences, kinetic parameter values (e.g., enzyme 𝑘cat and
𝐾m ), or tuples of income elasticity and standard error.

    Finally, we demonstrate how agentic literature curation plugs directly into an end-to-end scientific
discovery workflow through a case study on Bambara groundnut (Vigna subterranea), a nutritious,
drought-tolerant legume whose broader adoption is limited by prolonged seed cooking times. 32–34
Although direct genetic mapping in V. subterranea remains scarce, 35–37 substantial trait-mapping
literature exists across related legumes. 38–41 Using dataset-curator in Antigravity to curate cross-
species genetic associations from the literature and map conserved syntenic candidates onto the
Bambara groundnut genome, we illustrate how automated data curation can unlock prior experimental
knowledge to accelerate target prioritization in under-resourced fields.


2. Methods

2.1. Skills

Building upon the Antigravity for science 42 environment and set of skills already released to date, 43 we
introduce the dataset-curator skill bundle to guide users through an end-to-end data curation workflow
in an interactive environment. As shown in our results section, the underlying data extraction and
cleaning capabilities of the newest frontier models are already strong. The value of the skill lies in
leading the researcher from an open-ended question to a well-specified curation task, orchestrating

                                                                                                        2

## Page 3

Accurate Scientific Dataset Curation with Gemini




Figure 2 | Interactive dataset-curator user interface in Antigravity. (A) Collaborative query and
scope clarification with the user. (B) Proposed JSON extraction schema with field-level provenance
specifications. (C) Live subagent pipeline status across search, retrieval, extraction, and validation
stages. (D) Interactive Curated Dataset Viewer table with click-to-highlight provenance linked directly
to the source PDF.


automated retrieval and parallel subagent execution, and making manual data verification easy.
    Rather than immediately launching an extraction from an underspecified prompt, dataset-curator
begins with a collaborative scoping dialogue (Figure 2A). The agent asks a short set of targeted
clarifying questions: for example, narrowing the target publication cohort, selecting which domain
measurements and experimental conditions to capture, and choosing the collection size and verification
depth. This dialogue prevents the model from making assumptions when faced with ambiguity and
gives the user an opportunity to scale the size of the request to control compute spend. Based on
the user’s responses, the agent proposes an explicit JSON schema specifying field names, data types,
normalized units, and provenance metadata for user review and refinement before execution begins
(Figure 2B).
    Once the task scope and schema are confirmed, the agent translates the user’s criteria into
structured bibliographic queries across literature APIs including PubMed, Europe PMC, OpenAlex,
and arXiv (when source documents are not already pre-specified) and retrieves open-access full
texts and supplementary archives using rate-limited paper-finder scripts that log source metadata.
A partner paper-processing skill then programmatically decomposes PDFs, XMLs, Word documents
(DOCX), and spreadsheets (XLSX and CSV) into structured, LLM-readable text and table manifests.
This prevents common extraction pitfalls observed in practice, such as dropping rows when PDF tables
span page breaks, overlooking secondary tabs in multi-sheet workbooks, or stopping after reading
only an abstract. For collections larger than a few papers, the orchestrating agent writes the approved
schema and domain rules to disk and parallelizes extraction across bounded waves of subagents;
each subagent curates an individual paper or small batch in an isolated context window and writes
structured per-paper outputs to disk for deterministic aggregation.
    Throughout the run, users can monitor progress and inspect records in the Curated Dataset Viewer,
an interactive sidecar panel in the Antigravity interface. As soon as curation begins, the sidecar’s


                                                                                                     3

## Page 4

Accurate Scientific Dataset Curation with Gemini



Pipeline tab displays a live progress bar and stage tracker across search, full-text retrieval, parallel
subagent extraction, and validation (Figure 2C). As subagent batches finish and merge on disk, rows
stream into the Data Table tab so users can browse, sort, filter, and export the growing dataset to CSV
or Excel (.xlsx) in real time. Crucially, every record pairs normalized schema values with verbatim
source quotes that are deterministically checked against the local files to compute page, row, and
bounding-box coordinates. Clicking any data table cell in the viewer opens the corresponding source
PDF or supplementary spreadsheet directly next to the table with the supporting passage or cell
highlighted, raising warnings for any provenance attributes that cannot be recovered from the source
document (Figure 2D). Because computing cell-level bounding-box coordinates increases output
token cost, full provenance verification runs automatically only on smaller interactive queries (≤ 10
documents and ≤ 100 pages), while larger batch runs record lightweight page-level provenance by
default with opt-in full verification at completion.


2.2. Benchmarks

Table 1 | Curator benchmark datasets included in the evaluation suite, their scientific domains, and
the number of evaluated open-access papers and ground-truth (GT) rows in each benchmark. Datasets
with more than 200 open-access papers are capped at the first 200 papers.

 Dataset                         Domain                                                   Papers    GT Rows
 DeNovoDB 44                     Biology                                                       19    32,602
 Enzyme Kinetics 45              Biochemistry                                                 142     1,155
 Plant NLR 46                    Biology                                                       39        52
 Forest Carbon 47                Ecology                                                       44       440
 Water Demand Elasticity 48      Economics                                                     32       148
 Labor Skill Substitution 49     Economics                                                     29       383
 MeOx Nanoparticles 50           Materials Science / Chemistry                                 12       156
 Ionic Liquids 51                Chemistry                                                     49     1,331
 Crystallography COD 52          Chemistry / Crystallography                         200 (capped)       706
 Superconductor 𝑇𝑐 53            Physics / Materials Science                                   70       143
 NASA Exoplanet 54               Astronomy / Astrophysics                            200 (capped)    10,312
 ERA Agriculture 55              Agricultural Science                                200 (capped)     9,286
 Total                                                                                     1,036     56,714

    In order to assess data curation capabilities across a representative range of disciplines, we selected
12 manually curated datasets spanning the natural, physical, and social sciences (Table 1). Each
benchmark is defined by a set of open-access source publications, a target extraction schema describing
the data to be collected, and the specific fields programmatically scored against the published ground-
truth curation, as detailed in Appendix A (Table 3). Because every benchmark draws directly from
open-access primary literature paired with publicly available reference datasets, and the complete
extraction schemas and grading criteria are specified in Table 3, the evaluation tasks are reproducible
from the cited sources without requiring separate redistribution of the underlying corpora.
    We assess a selection of frontier and cost-efficient models and accompanying agentic harnesses
available as of the publication of this document (Table 2), including the Gemini 4 series—Carbon,
Neon, 56 Argon, and the lightweight Hydrogen 57 —alongside Gemini 3.5 and 3.8 Flash, Claude Fable
5.2, and GPT-6.2 Astra. All models with thinking levels were set to high.
    Evaluations were carried out in two main modes: single-paper and bulk. In the single-paper


                                                                                                              4

## Page 5

Accurate Scientific Dataset Curation with Gemini



Table 2 | Evaluated model and agent harness combinations and pinned harness versions.

                     Model                     Harness                 Harness Version
                     Gemini 3.5 Flash          Antigravity SDK         v0.1.20
                     Gemini 3.8 Flash          Antigravity SDK         v0.1.20
                     Gemini 4 Hydrogen         Antigravity SDK         v0.1.20
                     Gemini 4 Argon            Antigravity SDK         v0.1.20
                     Gemini 4 Neon             Antigravity SDK         v0.1.20
                     Gemini 4 Carbon           Antigravity SDK         v0.1.20
                     Claude Fable 5.2          Claude Code             v2.1.296
                     GPT-6.2 Astra             Codex                   v0.154.0


evaluations, we ask the system to curate data from a single paper at a time and aggregate scores
across those separate requests. Bulk evaluations are conducted by presenting the full list of papers in
a single request for each benchmark.
    Reported per-paper costs are computed from actual input, prompt-cache read/write, reason-
ing/thinking, and output tokens consumed across each agent trajectory, priced at standard non-
promotional public API list rates as of December 1, 2026 (e.g., Gemini 4 Carbon and Argon at $4/$20
per 1M input/output tokens and Gemini 3.8 Flash at $1.50/$7.50, rather than temporary introductory
launch discounts; prices are subject to change). Reported costs cover model API calls only and ex-
clude agent harness software (Google Antigravity, Claude Code, OpenAI Codex), container/compute
overhead, and automated evaluation scoring.


3. Results

3.1. Data Curation Evaluation

The baseline capabilities of LLMs and agentic systems have improved rapidly over the last year. For
example, multi-paper batch accuracy increased more than three-fold from Gemini 3.5 Flash (0.12–
0.13 F1) to Gemini 3.8 Flash and Hydrogen (0.44 F1). Larger models are substantially more capable:
Gemini 4 Carbon and Claude Fable 5.2 achieve top overall accuracy (0.65–0.68 F1), while Gemini 4
Neon closely follows at 0.61–0.63 F1 (0.61 without skill; 0.63 with skill), exceeding GPT-6.2 Astra
(0.59–0.60 F1) and Gemini 4 Argon with the skill (0.57 F1; 0.62 without skill) (Figure 3A).
    In particular, models have advanced in the capability of managing and executing larger-scale
curation tasks in which tens to hundreds of papers are specified as opposed to just single papers
(Figure 3B). The gap between single-paper and batch curation has narrowed from over 40% in Gemini
3.5 Flash to roughly 20% in the Flash-tier models, 10% or less in Gemini 4 Neon and Argon, and
roughly 5% or less in Gemini 4 Carbon, Claude Fable 5.2, and GPT-6.2 Astra.
    We can characterize the gains in performance by comparing trajectories of operations different
models traverse in the process of performing the tasks in these benchmarks. For example, Gemini 3.5
Flash typically fails to reach for supplements such as CIF or XLSX files for benchmarks that require
accessing this information (Crystallography COD and DeNovoDB), resulting in low performance on
these tasks and also demonstrating the importance of supplemental material access in scientific data
collection efforts generally. Turning to the loss patterns in Gemini 3.8 Flash in curating batches
of papers compared to single papers, we notice this model commonly starts by reading just the
abstract and does not continue if it finds relevant information there. This hurts completeness. By
contrast, Gemini 4 Neon sustains strong multi-paper completeness across both supplement-heavy

                                                                                                      5

## Page 6

Accurate Scientific Dataset Curation with Gemini




Figure 3 | (A) Mean precision, recall, and F1 across 𝑁 = 12 benchmarks in multi-paper batch mode
without and with the curator skill (* 𝑁 = 11 without the skill for Gemini 4 Neon [omitting Plant
NLR] and GPT-6.2 Astra [omitting Ionic Liquids], where each model triggered a single-benchmark
safety refusal; 𝑁 = 12 for all other bars and all models with the skill). (B) Comparison of mean
accuracy (F1) in single-paper versus multi-paper batched modes across the same benchmark sets. (C)
Per-benchmark multi-paper batch performance matrix across all 𝑁 = 12 benchmarks (paper counts 𝑛
shown per row).



                                                                                                6

## Page 7

Accurate Scientific Dataset Curation with Gemini



and dense tabular/text benchmarks—matching or approaching Gemini 4 Carbon on tasks such as
Crystallography COD, DeNovoDB, Superconductor 𝑇𝑐 , Ionic Liquids, Enzyme Kinetics, and NASA
Exoplanet (Figure 3C). Comparing where Gemini 4 Neon and Carbon succeed relative to 3.8 Flash,
we find examples where precision is enhanced by omitting irrelevant material, such as “candidate”
planets as opposed to verified ones requested in the NASA benchmark. Notably, two models triggered
baseline safety refusals on benign scientific benchmarks without the skill—Gemini 4 Neon on Plant
NLR and GPT-6.2 Astra on Ionic Liquids—whereas structured task framing with the curator skill
avoided both refusals (recovering 0.82 and 0.61 F1, respectively; Figure 3C).
    Our aim in developing the skill is to provide interactive and trust-building functionality while
retaining similar accuracy. Very minor differences are observed, and users may choose to only engage
the skill to run small batches for interactive iteration and then rely on the native model capabilities
for final larger runs.
   Taking a look more deeply into the accuracy across different domains, we find that some fields
have more consistent ontologies of terms compared to others. For example, agricultural management
practice classification may have more ambiguities than protein sequences, though both are scored
on an exact-match basis. Additionally, we noticed in examining discrepancies between model and
ground truth curation that, in several instances, the ground truth had a typo or mistake. Where we
had capacity and expertise to manually correct these, we did so.


3.2. Data Curation Cost

While the human cost of data curation could be measured in hours to years of labor, LLM costs are
measured in number of tokens and compute cost, which scales with the size of the model and the
number of tokens it consumes.
    Examining the token efficiency of the models on average across curation tasks (Figure 4A), we
find that Gemini 4 Carbon is the most token-heavy (1.31M–1.65M tokens per paper), which perhaps
contributes to its ability to deeply and comprehensively investigate documents for the required facts.
By contrast, GPT-6.2 Astra (0.19M–0.39M) and Gemini 4 Neon (0.34M–0.63M) are markedly more
token-efficient among the high-accuracy models, consuming substantially fewer tokens than Claude
Fable 5.2 (0.86M–1.00M) and Carbon—and even fewer than Gemini 3.8 Flash (0.64M–0.69M).
    In terms of monetary cost, which takes into account the public pricing of the models’ token
consumption (with cached or reused tokens having a much lower price), Claude Fable 5.2 is the
most expensive per paper ($1.30–$1.71), slightly ahead of Gemini 4 Carbon ($1.05–$1.19) despite
Carbon’s higher token volume, whereas Gemini 4 Neon is substantially cheaper at $0.22–$0.38 per
paper—undercutting both GPT-6.2 Astra ($0.34–$0.71) and Gemini 4 Argon ($0.42–$0.66) and
approaching the cost tier of the smaller Flash and Hydrogen models ($0.06–$0.16) (Figure 4B).
Comparing cost and accuracy across models highlights Gemini 4 Neon as a particularly cost-effective
option: Neon achieves 0.61–0.63 F1 (compared with 0.65–0.68 F1 for Carbon and Fable) at roughly
one-fifth to one-third the cost of Carbon and Fable and roughly half to two-thirds the cost of Argon
and Astra, while Gemini 4 Carbon achieves top-tier accuracy alongside Claude Fable 5.2 for a slightly
lower cost per paper (Figure 4C).


3.3. Data Curation Use Case

In order to demonstrate how literature curation could be useful within a new domain and discovery
workflow, we turn to a field with relatively sparse existing curation efforts but great opportunity.
Scientific discovery frequently relies on transferring mechanistic insights from well-studied model


                                                                                                      7

## Page 8

Accurate Scientific Dataset Curation with Gemini




Figure 4 | (A) Mean token consumption per paper (cached input, uncached input, and output +
reasoning tokens) across 𝑁 = 12 benchmarks without and with the curator skill (* 𝑁 = 11 without the
skill for Gemini 4 Neon [omitting Plant NLR] and GPT-6.2 Astra [omitting Ionic Liquids]; 𝑁 = 12 for
all other bars and all models with the skill). (B) Standard/target API list cost per paper (USD) across
models without and with the skill. (C) Multi-paper batch accuracy (F1) versus API cost per paper
(USD, log scale).


organisms to understudied species where direct experimental data remain sparse. 58,59 In agricultural
science, this challenge is particularly acute for “orphan” or “opportunity” crops, species that are not
globally traded and thus lack the investment required to overcome key barriers to genetic improvement
and widespread adoption 60–62 but often possess exceptional climate-change resilience, nutritional
value, and cultural value. Bambara groundnut (Vigna subterranea), an indigenous African nitrogen-
fixing legume, exemplifies this opportunity. 33 Capable of thriving in harsh, semi-arid climates and
marginal soils, its seeds offer a near-complete nutritional profile. 33,34,63 However, wider utilization
of Bambara groundnut is severely constrained by its prolonged cooking time (often 3–4 hours),
which imposes a heavy domestic labor burden and increases firewood and charcoal consumption
along with driving emissions and reduced air quality, deterring consumers and commercial food
processors. 32–34,64–66
    Very few studies have directly addressed this deficiency by mapping the genetic architecture
of cooking time in V. subterranea 35–37 ; however, extensive research has been conducted in related
fabaceous legumes such as common bean (Phaseolus vulgaris) 38,39,41 and cowpea (Vigna unguicu-
lata). 40,67 For a human curator, synthesizing such cross-species evidence presents formidable practical

                                                                                                      8

## Page 9

Accurate Scientific Dataset Curation with Gemini



challenges: relevant genetic associations are scattered across fragmented literature, reported using
inconsistent trait vocabularies (spanning cooking time, water absorption, hydration capacity, seed-
coat permeability, and cotyledon texture) and gene model identifiers and coordinates, split across
dense multi-row tables, supplementary spreadsheets, and narrative prose, and intermingled with
background findings from other species. To evaluate how agentic curation can assist domain scientists
in this setting, four agricultural domain experts at Sabaragamuwa University of Sri Lanka (SUSL)
manually curated a held-out test set of six cross-species legume genetics papers. Every paper was
curated independently by two researchers, requiring an estimated 382 curator-hours in total across
the six studies. To form the reference dataset, we reconciled the two independent curations for each
study by choosing just one golden record for each paper (evaluating models against either curator’s
pass individually yields nearly identical overall F1 scores). We then compared agentic extraction
performance against this held-out expert dataset and investigated where human and agent curations
diverged (Figure 5A), before integrating the curated dataset into an end-to-end comparative genomics
workflow to prioritize candidate genes for reducing Bambara cooking time (Figure 5B).
    Comparing agentic curation against the held-out SUSL dataset (Figure 5A) shows that the models
recover the vast majority of the expert-curated associations (0.80–0.91 recall) while achieving
measured precision (0.66–0.78) at or above the direct agreement between the two independent
human curators themselves (0.66 precision and recall, 0.60 F1 for Human R1 vs. R2). This moderate
human-to-human overlap reflects how easily even trained specialists can differ in table completeness
and trait grouping across complex genetics articles, and a thorough analysis of the discrepancies
between the agentic outputs and the manual curations highlights strong complementarity between
human and agentic workflows. On one hand, because manually extracting every locus, marker, and
trait permutation across dense tables and prose is tedious and fatiguing, the agentic system reliably
recovers valid associations that were missed or consolidated during manual curation. For instance, the
agentic extractions capture all 25 rows of a mung bean review’s candidate-gene table (compared to 10
of 25 rows captured in the manual pass) and surface additional associations embedded in narrative
prose—including an association between the Asp locus and seed hydration capacity. Although these
valid extractions penalize apparent precision when scored strictly against the manual dataset, they
directly improve the completeness of the resulting resource. On the other hand, examining the agent’s
genuine false positives illustrates not where the agents hallucinate but where expert human judgment
remains important: the agent errs toward over-inclusion, retaining positional genes within mapped
chromosomal intervals that the study authors examined but judged unlikely to be causal. Perhaps the
preference for author-vetted associations could have been added to the agents’ extraction criteria.
Overall, these comparisons show that while literature curation is complex enough that even trained
specialists frequently diverge, agents already achieve the high recall needed to turn weeks of manual
reading into a tractable review and refinement task.
    Moving beyond the held-out benchmark above to demonstrate how data curation enables end-to-
end candidate discovery, we combined the data curation flow with the additional downstream task of
proposing which of those cooking-time-associated genetic markers have counterparts in the Bambara
groundnut genome and therefore could be viable candidates for causal manipulation studies aiming
to optimize the cooking time of this orphan crop (Figure 5B).
    The entire workflow can be posed as a single /goal for Antigravity: “Execute an end-to-end
literature discovery, genetic association curation, and comparative genomics workflow for legume
cookability” (see Prompt 1). The system takes advantage of the Antigravity Science Skills Plugin
literature search tools, including PMC and OpenAlex, to find 245 unique papers across the fielded
database queries (706 unique papers including full-text exploratory sweeps), 8 of which were selected
as open-access primary studies with full-text PMC tables containing relevant gene–phenotype associa-
tions. A total of 299 unique genes (902 total genetic association records, including 235 unique genes


                                                                                                    9

## Page 10

Accurate Scientific Dataset Curation with Gemini




Figure 5 | (A) Precision, recall, and F1 of agentic data curation compared against the held-out dataset
of fabaceous legume cookability associations manually curated by domain experts at Sabaragamuwa
University of Sri Lanka (SUSL), alongside inter-curator agreement between the two independent
human curations (Human R1 vs. R2). (B) End-to-end agentic discovery workflow translating curated
cross-species legume genetic associations into prioritized syntenic candidate orthologs in Bambara
groundnut (Vigna subterranea).


directly linked to cookability, hydration, seed coat, or texture traits) surfaced, with key loci having
mentions across multiple papers and populations. Of the total surfaced, 33 prioritized candidate
genes (out of 299 provenance-verified genes across 902 verified records) met the specified criteria for
high-confidence functional prioritization (see Prompt 1). With access to a Bambara genome assembly
[unpublished, Sean Mayes et al.], synteny mapping 35 revealed 31 unique V. subterranea orthologs
(across 37 syntenic gene and QTL hotspot mappings) with high-confidence regions mapped to the
Bambara genome. These could be carried forward to causal studies such as CRISPR modification of
the candidate genes followed by seed cooking time experiments.
    This agentic workflow for finding gene candidates linked to traits of interest via exhaustive
literature curation and synteny mapping could be widely applicable not only to Bambara groundnut,
but also to other crop species or any gene–trait mapping exercise. Without investigating deeply, we
can advise that a literature-first, data-driven agentic approach to hypothesis generation will be strictly
more accurate and useful than more LLM-first speculative approaches.


4. Discussion
While data curation is a relatively simple task that on the surface requires less abstract thinking
and ideation than hypothesis generation, 68 the recent emergence of acceptable performance on our
curation benchmarks reflects the deceptively difficult nature of this task.
   Future work to decrease the cost of these operations while maintaining the same standard of
capabilities will unlock the widespread use of agentic systems for data retrieval and processing tasks.
Scaling these tasks across large corpora of literature, patents, or other technical documents unlocks

                                                                                                       10

## Page 11

Accurate Scientific Dataset Curation with Gemini



the possibility of massive collections of well-curated data to enable further machine learning modeling
capabilities and progress.
   Clerical and knowledge work tasks will move from hunting data to making the right requests and
constraints based on one’s problem of interest. Agentic data curation and processing frees up human
capacity that can then be unlocked for data-informed creativity, decision making, and impact delivery.
    As scientific hypothesis testing and discoveries are increasingly pursued or assisted by artificial
intelligence, conversion of the world’s unstructured but human-readable knowledge to ordered datasets
will allow for faster testing of AI- and human-conceived hypotheses. Crucially, although models and
the hardware to computationally evaluate hypotheses may improve exponentially, the creation of data
in most fields is subject to physical, biological, and policy constraints and thus unlikely to accelerate,
making it increasingly rate-limiting. Making these written resources accessible through AI-assisted
data curation is of highest value in under-resourced fields where ongoing funding is not available
to maintain curated datasets or pay for manual curators, as have been instrumental at UniProt, 69
the PDB, 70 PubMed MeSH, 71 and the NASA CASEI project, 72,73 for example. Furthermore, as we
illustrate in this manuscript, the curation of data in under-resourced scientific fields and neighboring
domains allows for data sharing to accelerate discovery in fields where little to no data exist, such as
for orphan crops like Bambara groundnut. However, even well-resourced fields are likely to benefit by
being able to more easily access and borrow information from adjacent disciplines or species, in the
case of biology. Additionally, an automated capacity to curate scientific data not only enables novel
analyses by combining across existing underpowered datasets, but also increases robustness in the
scientific record by enabling automated assessment of the reproducibility of published results.


Acknowledgements
We thank Kathryn Tunyasuvunakool, Josh Abramson, Charlie Taylor, Ottavia Bertolli, Victoria John-
ston, Sebastian Nowozin, and Yunhan Xu for their foundational engineering, program management,
and product contributions; Joshua Pan for technical review; Zoi Tsangalidou, Sukhdeep Singh, Ngân
Vũ, Juan Mateos-Garcia, Jack Mason, Agata Laydon, Roz Onions, Risha Patel, Uchechi Okereke,
Rebecca Bland, Phoebe Kirk, and Molly Beck for cross-functional, partnership, and legal support;
and our external research collaborators including The Sainsbury Laboratory, the Pandemic Sciences
Institute, and Duke University for domain validation and feedback.


References
 1. Pearl Brereton, Barbara A. Kitchenham, David Budgen, Mark Turner, and Mohamed Khalil.
    Lessons from applying the systematic literature review process within the software engineering
    domain. Journal of Systems and Software, 80(4):571–583, 2007. doi: 10.1016/j.jss.2006.07.009.
 2. Doug Howe, Maria Costanzo, Petra Fey, Takashi Gojobori, Linda Hannick, Winston Hide, David P.
    Hill, Renate Kania, Mary Schaeffer, Susan St Pierre, Simon Twigger, Owen White, and Seung Yon
    Rhee. Big data: The future of biocuration. Nature, 455(7209):47–50, 2008. doi: 10.1038/
    455047a.
 3. Sean Kandel, Andreas Paepcke, Joseph M. Hellerstein, and Jeffrey Heer. Enterprise data analysis
    and visualization: An interview study. IEEE Transactions on Visualization and Computer Graphics,
    18(12):2917–2926, 2012. doi: 10.1109/TVCG.2012.219.
 4. Rohit Borah, Andrew W. Brown, Patrice L. Capers, and Kathryn A. Kaiser. Analysis of the time
    and workers needed to conduct systematic reviews of medical interventions using data from the

                                                                                                       11

## Page 12

Accurate Scientific Dataset Curation with Gemini



    PROSPERO registry. BMJ Open, 7(2):e012545, 2017. doi: 10.1136/bmjopen-2016-012545. URL
    https://doi.org/10.1136/bmjopen-2016-012545.
 5. John P. A. Ioannidis, T. D. Stanley, and Hristos Doucouliagos. The power of bias in economics
    research. The Economic Journal, 127(605):F236–F265, 2017. doi: 10.1111/ecoj.12461.

 6. Jessica Gurevitch, Julia Koricheva, Shinichi Nakagawa, and Gavin Stewart. Meta-analysis and the
    science of research synthesis. Nature, 555(7695):175–182, 2018. doi: 10.1038/nature25753.
    URL https://doi.org/10.1038/nature25753.

 7. Monica Agrawal, Stefan Hegselmann, Hunter Lang, Yoon Kim, and David Sontag. Large
    language models are few-shot clinical information extractors. In Proceedings of the 2022
    Conference on Empirical Methods in Natural Language Processing, pages 1998–2022. Associ-
    ation for Computational Linguistics, 2022. doi: 10.18653/v1/2022.emnlp-main.130. URL
    http://dx.doi.org/10.18653/v1/2022.emnlp-main.130.
 8. Gerald Gartlehner, Leila Kahwati, Rainer Hilscher, Ian Thomas, Shannon Kugley, Karen Crotty,
    Meera Viswanathan, Barbara Nussbaumer-Streit, Graham Booth, Nathaniel Erskine, Amanda
    Konet, and Robert Chew. Data extraction for evidence synthesis using a large language model: A
    proof-of-concept study. Research Synthesis Methods, 15(4):576–589, March 2024. ISSN 1759-2887.
    doi: 10.1002/jrsm.1710. URL http://dx.doi.org/10.1002/jrsm.1710.

 9. John Dagdelen, Alexander Dunn, Sanghoon Lee, Nicholas Walker, Andrew S. Rosen, Gerbrand
    Ceder, Kristin A. Persson, and Anubhav Jain. Structured information extraction from scien-
    tific text with large language models. Nature Communications, 15(1):1418, February 2024.
    ISSN 2041-1723. doi: 10.1038/s41467-024-45563-x. URL http://dx.doi.org/10.1038/
    s41467-024-45563-x.
10. Marco Guevara, Shan Chen, Spencer Thomas, Tafadzwa L. Chaunzwa, Idalid Franco, Benjamin H.
    Kann, Shalini Moningi, Jack M. Qian, Madeleine Goldstein, Susan Harper, Hugo J. W. L. Aerts,
    Paul J. Catalano, Guergana K. Savova, Raymond H. Mak, and Danielle S. Bitterman. Large
    language models to identify social determinants of health in electronic health records. npj Digital
    Medicine, 7(1):6, January 2024. ISSN 2398-6352. doi: 10.1038/s41746-023-00970-0. URL
    http://dx.doi.org/10.1038/s41746-023-00970-0.
11. Yubo Ma, Yixin Cao, Yong Hong, and Aixin Sun. Large language model is not a good few-shot
    information extractor, but a good reranker for hard samples! In Findings of the Association for
    Computational Linguistics: EMNLP 2023, pages 10572–10601. Association for Computational
    Linguistics, 2023. doi: 10.18653/v1/2023.findings-emnlp.710. URL http://dx.doi.org/10.
    18653/v1/2023.findings-emnlp.710.
12. Avanika Narayan, Ines Chami, Laurel Orr, and Christopher Ré. Can foundation models wrangle
    your data? Proceedings of the VLDB Endowment, 16(4):738–746, December 2022. ISSN 2150-
    8097. doi: 10.14778/3574245.3574258. URL http://dx.doi.org/10.14778/3574245.
    3574258.
13. Xiang Wei, Xingyu Cui, Ning Cheng, Xiaobin Wang, Xin Zhang, Shen Huang, Pengjun Xie,
    Jinan Xu, Yufeng Chen, Meishan Zhang, Yong Jiang, and Wenjuan Han. ChatIE: Zero-shot
    information extraction via chatting with ChatGPT. arXiv preprint arXiv:2302.10205, 2023. URL
    https://arxiv.org/abs/2302.10205.
14. Google. Antigravity. https://antigravity.google/, 2026. Agentic AI development plat-
    form.

                                                                                                    12

## Page 13

Accurate Scientific Dataset Curation with Gemini



15. Anthropic. Claude Code. https://www.anthropic.com/claude-code, 2025. Agentic
    coding assistant for the terminal.

16. Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan, Henrique Ponde de Oliveira Pinto, Jared
    Kaplan, Harri Edwards, Yuri Burda, Nicholas Joseph, Greg Brockman, Alex Ray, Raul Puri,
    Gretchen Krueger, Michael Petrov, Heidy Khlaaf, Girish Sastry, Pamela Mishkin, Brooke Chan,
    Scott Gray, Nick Ryder, Mikhail Pavlov, Alethea Power, Lukasz Kaiser, Mohammad Bavarian,
    Clemens Winter, Philippe Tillet, Felipe Petroski Such, Dave Cummings, Matthias Plappert, Fotios
    Chantzis, Elizabeth Barnes, Ariel Herbert-Voss, William Hebgen Guss, Alex Nichol, Alex Paino,
    Nikolas Tezak, Jie Tang, Igor Babuschkin, Suchir Balaji, Shantanu Jain, William Saunders,
    Christopher Hesse, Andrew N. Carr, Jan Leike, Josh Achiam, Vedant Misra, Evan Morikawa,
    Alec Radford, Matthew Knight, Miles Brundage, Mira Murati, Katie Mayer, Peter Welinder, Bob
    McGrew, Dario Amodei, Sam McCandlish, Ilya Sutskever, and Wojciech Zaremba. Evaluating
    large language models trained on code. arXiv preprint arXiv:2107.03374, 2021. URL https:
    //arxiv.org/abs/2107.03374.
17. OpenAI. Codex CLI. https://github.com/openai/codex, 2025. Open-source agentic
    coding tool for the terminal.

18. Anomaly. OpenCode: Open-source AI coding agent. https://github.com/anomalyco/
    opencode, 2025. Terminal and desktop agentic development environment.
19. Anysphere. Cursor: The AI-first code editor. https://www.cursor.com, 2026. Agentic
    integrated development environment.

20. Shakked Noy and Whitney Zhang. Experimental evidence on the productivity effects of generative
    artificial intelligence. Science, 381(6654):187–192, 2023. doi: 10.1126/science.adh2586. URL
    https://doi.org/10.1126/science.adh2586.
21. Sida Peng, Eirini Kalliamvakou, Peter Cihon, and Mert Demirer. The impact of AI on developer
    productivity: Evidence from GitHub Copilot. arXiv preprint arXiv:2302.06590, 2023. doi:
    10.48550/arXiv.2302.06590. URL https://arxiv.org/abs/2302.06590.

22. Daniil A. Boiko, Robert MacKnight, Ben Kline, and Gabe Gomes. Autonomous chemical re-
    search with large language models. Nature, 624(7992):570–578, 2023. doi: 10.1038/
    s41586-023-06792-0. URL https://doi.org/10.1038/s41586-023-06792-0.

23. Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik
    Narasimhan. SWE-bench: Can language models resolve real-world GitHub issues? In International
    Conference on Learning Representations (ICLR), 2024. URL https://openreview.net/forum?
    id=VTF8yNQM66. arXiv:2310.06770.
24. Albert Ziegler, Eirini Kalliamvakou, X. Alice Li, Andrew Rice, Devon Rifkin, Shawn Simister,
    Ganesh Sittampalam, and Edward Aftandilian. Measuring GitHub Copilot’s impact on productivity.
    Communications of the ACM, 67(3):54–63, 2024. doi: 10.1145/3633453. URL https://doi.
    org/10.1145/3633453.
25. Consensus. Consensus: AI search engine for scientific research. https://consensus.app,
    2024. Accessed: 2026-11-05.

26. Generative Expert Labs. Paperclip: An agent-native filesystem for scientific literature. https:
    //paperclip.gxl.ai, 2026.



                                                                                                13

## Page 14

Accurate Scientific Dataset Curation with Gemini



27. Google Scholar. Scholar Labs: An AI powered Scholar search.    Google Scholar
    Blog, November  2025.        URL https://scholar.googleblog.com/2025/11/
    scholar-labs-ai-powered-scholar-search.html. Accessed: 2026-11-05.
28. Elicit. Elicit: The AI research assistant. https://elicit.com, 2026.

29. Josh M. Nicholson, Milo Mordaunt, Patrice Lopez, Ashish Uppala, Domenic Rosati, Neves P.
    Rodrigues, Peter Grabitz, and Sean C. Rife. scite: A smart citation index that displays the
    context of citations and classifies their intent using deep learning. Quantitative Science Studies,
    2(3):882–898, November 2021. ISSN 2641-3337. doi: 10.1162/qss_a_00146. URL https:
    //doi.org/10.1162/qss_a_00146.
30. Anthropic. Claude Science, an AI workbench for scientists. https://www.anthropic.com/
    news/claude-science-ai-workbench, June 2026. Accessed: 2026-11-09.
31. AgentSkills. Agent Skills overview. https://agentskills.io/, 2026. Accessed: 2026-11-05.

32. Juliet Mubaiwa, Vincenzo Fogliano, Cathrine Chidewe, and Anita R. Linnemann. Hard-to-cook
    phenomenon in bambara groundnut (Vigna subterranea (L.) Verdc.) processing: Options to
    improve its role in providing food security. Food Reviews International, 33(2):167–194, 2017.
    doi: 10.1080/87559129.2016.1149864. URL https://doi.org/10.1080/87559129.2016.
    1149864.
33. Sean Mayes, Wai Kuan Ho, Hui Hui Chai, Xiuqing Gao, Aloyce C. Kundy, Kumbirai I. Mateva,
    Muhammad Zahrulakmal, Mohd Khairul Izwan Mohd Hahiree, Presidor Kendabie, Luis C. S.
    Licea, Festo Massawe, Tafadzwanashe Mabhaudhi, Albert T. Modi, Joseph N. Berchie, Stephen
    Amoah, Ben Faloye, Michael Abberton, Oyatomi Olaniyi, and Sayed N. Azam-Ali. Bambara
    groundnut: an exemplar underutilised legume for resilience under climate change. Planta, 250
    (3):803–820, 2019. doi: 10.1007/s00425-019-03191-6. URL https://doi.org/10.1007/
    s00425-019-03191-6.
34. Xin Lin Tan, Susan Azam-Ali, Ee Von Goh, Maysoun Mustafa, Hui Hui Chai, Wai Kuan Ho, Sean
    Mayes, Tafadzwanashe Mabhaudhi, Sayed Azam-Ali, and Festo Massawe. Bambara groundnut:
    An underutilized leguminous crop for global food security and nutrition. Frontiers in Nutrition,
    7:601496, 2020. doi: 10.3389/fnut.2020.601496. URL https://doi.org/10.3389/fnut.
    2020.601496.
35. Wai Kuan Ho, Hui Hui Chai, Presidor Kendabie, Nariman Salih Ahmad, Jaeyres Jani, Festo
    Massawe, Andrzej Kilian, and Sean Mayes. Integrating genetic maps in bambara groundnut
    [Vigna subterranea (L) Verdc.] and their syntenic relationships among closely related legumes.
    BMC Genomics, 18(1):192, 2017. doi: 10.1186/s12864-016-3393-8. URL https://doi.org/
    10.1186/s12864-016-3393-8.
36. Yue Chang, Huan Liu, Min Liu, Xuezhu Liao, Sunil Kumar Sahu, Yuan Fu, Bo Song, Shifeng
    Cheng, Robert Kariba, Samuel Muthemba, Prasad S. Hendre, Sean Mayes, Wai Kuan Ho, Anna E. J.
    Yssel, Presidor Kendabie, Sibo Wang, Linzhou Li, Alice Muchugi, Ramni Jamnadass, Haorong Lu,
    Shufeng Peng, Allen Van Deynze, Anthony Simons, Howard Yana-Shapiro, Yves Van de Peer, Xun
    Xu, Huanming Yang, Jian Wang, and Xin Liu. The draft genomes of five agriculturally important
    African orphan crops. GigaScience, 8(3):giy152, 2019. doi: 10.1093/gigascience/giy152. URL
    https://doi.org/10.1093/gigascience/giy152.
37. Xiuqing Gao, Hui Hui Chai, Wai Kuan Ho, Aloyce Callist Kundy, Kumbirai Ivyne Mateva, Sean
    Mayes, and Festo Massawe. Genetic linkage map construction and identification of QTLs associated

                                                                                                    14

## Page 15

Accurate Scientific Dataset Curation with Gemini



    with agronomic traits in bambara groundnut (Vigna subterranea (L.) Verdc.) using DArTseq-
    based SNP markers. Food and Energy Security, 12(1):e353, 2023. doi: 10.1002/fes3.353. URL
    https://doi.org/10.1002/fes3.353.
38. Karen A. Cichy, Jason A. Wiesinger, and Fernando A. Mendoza. Genetic diversity and genome-
    wide association analysis of cooking time in dry bean (Phaseolus vulgaris L.). Theoretical and
    Applied Genetics, 128(8):1555–1567, 2015. doi: 10.1007/s00122-015-2531-z. URL https:
    //doi.org/10.1007/s00122-015-2531-z.
39. M. Berry, P. Izquierdo, H. Jeffery, S. Shaw, S. Nchimbi-Msolla, and K. Cichy. QTL analysis of
    cooking time and quality traits in dry bean (Phaseolus vulgaris L.). Theoretical and Applied Genetics,
    133(7):2291–2305, 2020. doi: 10.1007/s00122-020-03598-w. URL https://doi.org/10.
    1007/s00122-020-03598-w.
40. Sylvester N. T. T. Addy, Karen A. Cichy, Hans Adu-Dapaah, Isaac K. Asante, Afutu Emmanuel, and
    Samuel K. Offei. Genetic studies on the inheritance of storage-induced cooking time in cowpeas
    [Vigna unguiculata (L.) Walp]. Frontiers in Plant Science, 11:444, 2020. doi: 10.3389/fpls.2020.
    00444. URL https://doi.org/10.3389/fpls.2020.00444.

41. Santiago Diaz, Daniel Ariza-Suárez, Raisa Ramdeen, Johan Aparicio, Nirmala Arunachalam,
    Carlos Hernandez, Harold Diaz, Henry Ruiz, Hans-Peter Piepho, and Bodo Raatz. Genetic
    architecture and genomic prediction of cooking time in common bean (Phaseolus vulgaris L.).
    Frontiers in Plant Science, 11:622213, 2021. doi: 10.3389/fpls.2020.622213. URL https:
    //doi.org/10.3389/fpls.2020.622213.
42. Taylor Applebaum, Žiga Avsec, Yannis Assael, Souradeep Basu, David Belanger, Ottavia
    Bertolli, Lara Román Castellanos, Jun Cheng, Alexey Cherepanov, Winnie Chow, Lucy Colwell,
    Pavol Drotár, Doug Fritz, Andreea Gane, Adam Gayoso, Alexander Karollus, Serhii Kashubin,
    Pushmeet Kohli, Oleg Kovalevskiy, David La, Natasha Latysheva, Michael V. LeVine, Victor
    Martin, Tanya Marwah, Sebastian Nowozin, Michael O’Neill, Joshua Pan, Filip Radlinski, John
    Reid, Luca Schulz, Sukhdeep Singh, Jamie Smith, Artem Sobolev, Kyle Taylor, Fei Tian, Ashok
    Thillaisundaram, Zoi Tsangalidou, Kathryn Tunyasuvunakool, Niels uit de Bos, Jue Wang, Tom
    Ward, Wei-Hung Weng, Lindsay Willmore, Zachary Wu, Yunhan Xu, and Augustin Žídek. Google
    DeepMind Science Skills for Antigravity: Towards efficient and reliable scientific workflows.
    Technical report, Google DeepMind, May 2026. URL https://storage.googleapis.com/
    deepmind-media/papers/google_deepmind_science_skills_for_antigravity_
    towards_efficient_and_reliable_scientific_workflows.pdf.
43. Google DeepMind Science Team. Science Skills for Antigravity: Open-source agentic ca-
    pabilities and tooling for scientific workflows. https://github.com/google-deepmind/
    science-skills, 2026. GitHub repository.
44. Tychele N. Turner, Qian Yi, Niklas Krumm, John Huddleston, Kendra Hoekzema, Holly A. F.
    Stessman, Anna-Lisa Doebley, Raphael A. Bernier, Deborah A. Nickerson, and Evan E. Eichler.
    denovo-db: a compendium of human de novo variants. Nucleic Acids Research, 45(D1):D804–D811,
    2017. ISSN 1362-4962. doi: 10.1093/nar/gkw865. URL http://dx.doi.org/10.1093/
    nar/gkw865.
45. Galen Wei, Xinchun Ran, Runeem Al-Abssi, and Zhongyue Yang. Finding the dark matter: Large
    language model-based enzyme kinetic data extractor and its validation. Protein Science, 34(9):
    e70251, August 2025. ISSN 1469-896X. doi: 10.1002/pro.70251. URL http://dx.doi.org/
    10.1002/pro.70251.


                                                                                                       15

## Page 16

Accurate Scientific Dataset Curation with Gemini



46. Jiorgos Kourelis, Toshiyuki Sakai, Hiroaki Adachi, and Sophien Kamoun. Ref PlantNLR is a
    comprehensive collection of experimentally validated plant disease resistance proteins from the
    NLR family. PLOS Biology, 19(10):e3001124, October 2021. ISSN 1545-7885. doi: 10.1371/
    journal.pbio.3001124. URL http://dx.doi.org/10.1371/journal.pbio.3001124.

47. Jacob J. Bukoski, Susan C. Cook-Patton, Cyril Melikov, Hongyi Ban, Jessica L. Chen, Elizabeth D.
    Goldman, Nancy L. Harris, and Matthew D. Potts. Rates and drivers of aboveground carbon
    accumulation in global monoculture plantation forests. Nature Communications, 13(1):4206,
    July 2022. ISSN 2041-1723. doi: 10.1038/s41467-022-31380-7. URL http://dx.doi.org/
    10.1038/s41467-022-31380-7.
48. Tomas Havranek, Zuzana Irsova, and Tomas Vlach. Measuring the income elasticity of water
    demand: The importance of publication and endogeneity biases. Land Economics, 94(2):259–283,
    May 2018. ISSN 1543-8325. doi: 10.3368/le.94.2.259. URL http://dx.doi.org/10.3368/
    le.94.2.259.
49. Tomas Havranek, Zuzana Irsova, Lubica Laslopova, and Olesia Zeynalova. Publication and
    attenuation biases in measuring skill substitution. Review of Economics and Statistics, 106(5):
    1187–1200, September 2024. ISSN 1530-9142. doi: 10.1162/rest_a_01227. URL http:
    //dx.doi.org/10.1162/rest_a_01227.
50. Agnieszka Gajewicz, Nicole Schaeublin, Bakhtiyor Rasulev, Saber Hussain, Danuta Leszczynska,
    Tomasz Puzyn, and Jerzy Leszczynski. Towards understanding mechanisms governing cytotoxicity
    of metal oxides nanoparticles: Hints from nano-QSAR studies. Nanotoxicology, 9(3):313–325,
    2015. ISSN 1743-5404. doi: 10.3109/17435390.2014.930195. URL http://dx.doi.org/
    10.3109/17435390.2014.930195.
51. Liana A. Arakelyan, Daria M. Arkhipova, Marina M. Seitkalieva, Anna V. Vavina, Liliya T. Sah-
    harova, Saniyat K. Kurbanalieva, Alexandra V. Posvyatenko, Ksenia S. Egorova, and Valen-
    tine P. Ananikov. A comprehensive dataset on cytotoxicity of ionic liquids. Scientific Data,
    11(1):1379, December 2024. ISSN 2052-4463. doi: 10.1038/s41597-024-04190-3. URL
    http://dx.doi.org/10.1038/s41597-024-04190-3.
52. Saulius Gražulis, Adriana Daškevič, Andrius Merkys, Daniel Chateigner, Luca Lutterotti, Miguel
    Quirós, Nadezhda R. Serebryanaya, Peter Moeck, Robert T. Downs, and Armel Le Bail. Crystal-
    lography Open Database (COD): an open-access collection of crystal structures and platform for
    world-wide collaboration. Nucleic Acids Research, 40(D1):D420–D427, 2012. ISSN 0305-1048.
    doi: 10.1093/nar/gkr900. URL http://dx.doi.org/10.1093/nar/gkr900.

53. Luca Foppiano, Pedro Baptista Castro, Pedro Ortiz Suarez, Kensei Terashima, Yoshihiko Takano,
    and Masashi Ishii. Automatic extraction of materials and properties from superconductors scientific
    literature. Science and Technology of Advanced Materials: Methods, 3(1):2153633, January 2023.
    ISSN 2766-0400. doi: 10.1080/27660400.2022.2153633. URL http://dx.doi.org/10.
    1080/27660400.2022.2153633.
54. R. L. Akeson, X. Chen, D. Ciardi, M. Crane, J. Good, M. Harbut, E. Jackson, S. R. Kane, A. C.
    Laity, S. Leifer, M. Lynn, D. L. McElroy, M. Papin, P. Plavchan, S. V. Ramírez, R. Rey, K. von Braun,
    M. Wittman, M. Abajian, B. Ali, C. Beichman, A. Beekley, G. B. Berriman, S. Berukoff, G. Bryden,
    B. Chan, S. Groom, C. Lau, A. N. Payne, M. Regelson, M. Saucedo, M. Schmitz, J. Stauffer, P. Wyatt,
    and A. Zhang. The NASA Exoplanet Archive: Data and tools for exoplanet research. Publications
    of the Astronomical Society of the Pacific, 125(930):989–999, August 2013. ISSN 1538-3873. doi:
    10.1086/672273. URL http://dx.doi.org/10.1086/672273.


                                                                                                      16

## Page 17

Accurate Scientific Dataset Curation with Gemini



55. Todd S. Rosenstock, Peter Steward, Namita Joshi, Christine Lamanna, Nictor Namoi, Lolita Muller,
    Akinwale O. Akinleye, Erica Atieno, Patrick Bell, Clara Champalle, William English, Anna-Sarah
    Eyrich, Angela Gitau, Dorcas Kagwiria, Hannah Kamau, Anna Madalinska, Lucas Manda, Scott
    McFatridge, Elijah Mumo, Alex Nduah, Babra Ombewa, Anatoli Poultouchidou, Janie Rioux, Meryl
    Richards, Julia Shuck, Helena Ström, and Katherine Tully. Effects of changing farming practices
    in African agriculture. Scientific Data, 11(1):958, September 2024. ISSN 2052-4463. doi: 10.
    1038/s41597-024-03805-z. URL http://dx.doi.org/10.1038/s41597-024-03805-z.

56. Koray    Kavukcuoglu.             Introducing          Gemini        4
                                                                https://blog.  Neon.
    google/innovation-and-ai/models-and-research/gemini-models/
    introducing-gemini-4-neon/, November 2026.   Google Keyword Blog, accessed
    2026-11-25.

57. Koray    Kavukcuoglu.           Introducing         Gemini       4     Hydrogen.
                                                                 https://blog.
    google/innovation-and-ai/models-and-research/gemini-models/
    introducing-gemini-4-hydrogen/, November 2026. Google Keyword Blog, accessed
    2026-11-13.

58. Steven B. Cannon, Gregory D. May, and Scott A. Jackson. Three sequenced legume genomes
    and many crop species: Rich opportunities for translational genomics. Plant Physiology, 151(3):
    970–977, 2009. doi: 10.1104/pp.109.144659. URL https://doi.org/10.1104/pp.109.
    144659.
59. Toni Gabaldón and Eugene V. Koonin. Functional and evolutionary implications of gene orthology.
    Nature Reviews Genetics, 14(5):360–366, 2013. doi: 10.1038/nrg3456. URL https://doi.
    org/10.1038/nrg3456.
60. S. Mayes, F. J. Massawe, P. G. Alderson, J. A. Roberts, S. N. Azam-Ali, and M. Hermann. The
    potential for underutilized crops to improve security of food production. Journal of Experimental
    Botany, 63(3):1075–1079, 2012. doi: 10.1093/jxb/err396. URL https://doi.org/10.1093/
    jxb/err396.
61. Festo Massawe, Sean Mayes, and Acga Cheng. Crop diversity: An unexploited treasure trove for
    food security. Trends in Plant Science, 21(5):365–368, 2016. doi: 10.1016/j.tplants.2016.02.006.
    URL https://doi.org/10.1016/j.tplants.2016.02.006.

62. Tafadzwanashe Mabhaudhi, Vimbayi Grace Petrova Chimonyo, Sithabile Hlahla, Festo Massawe,
    Sean Mayes, Luxon Nhamo, and Albert Thembinkosi Modi. Prospects of orphan crops in climate
    change. Planta, 250(3):695–708, 2019. doi: 10.1007/s00425-019-03129-y. URL https:
    //doi.org/10.1007/s00425-019-03129-y.
63. Razlin Azman Halimi, Bronwyn J. Barkla, Sean Mayes, and Graham J. King. The potential of
    the underutilized pulse bambara groundnut (Vigna subterranea (L.) Verdc.) for nutritional food
    security. Journal of Food Composition and Analysis, 77:47–59, 2019. doi: 10.1016/j.jfca.2018.12.
    008. URL https://doi.org/10.1016/j.jfca.2018.12.008.

64. Keshun Liu and Malcolm C. Bourne. Cellular, biological, and physicochemical basis for the
    hard-to-cook defect in legume seeds. Critical Reviews in Food Science and Nutrition, 35(4):
    263–298, 1995. doi: 10.1080/10408399509527702. URL https://doi.org/10.1080/
    10408399509527702.
65. Sophie Bonjour, Heather Adair-Rohani, Jennyfer Wolf, Nigel G. Bruce, Sumi Mehta, Annette
    Prüss-Ustün, Maureen Lahiff, Eva A. Rehfuess, Vinod Mishra, and Kirk R. Smith. Solid fuel use

                                                                                                  17

## Page 18

Accurate Scientific Dataset Curation with Gemini



    for household cooking: Country and regional estimates for 1980–2010. Environmental Health
    Perspectives, 121(7):784–790, 2013. doi: 10.1289/ehp.1205987. URL https://doi.org/10.
    1289/ehp.1205987.
66. Juliet Mubaiwa, Vincenzo Fogliano, Cathrine Chidewe, Evert Jan Bakker, and Anita R. Linnemann.
    Utilization of bambara groundnut (Vigna subterranea (L.) Verdc.) for sustainable food and
    nutrition security in semi-arid regions of Zimbabwe. PLOS ONE, 13(10):e0204817, 2018. doi: 10.
    1371/journal.pone.0204817. URL https://doi.org/10.1371/journal.pone.0204817.

67. S. Suzanne Nielsen, Wendy E. Brandt, and Bir B. Singh. Genetic variability for nutritional com-
    position and cooking time of improved cowpea lines. Crop Science, 33(3):469–472, 1993.
    doi: 10.2135/cropsci1993.0011183x003300030010x. URL https://doi.org/10.2135/
    cropsci1993.0011183x003300030010x.
68. Juraj Gottweis, Wei-Hung Weng, Alexander Daryin, Tao Tu, Petar Sirkovic, Artiom Myaskovsky,
    Grzegorz Glowaty, Felix Weissenberger, Alessio Orlandi, Dan Popovici, Anil Palepu, Keran Rong,
    Ryutaro Tanno, Khaled Saab, Fan Zhang, Jacob Blum, Andrew Carroll, Kavita Kulkarni, Nenad
    Tomašev, Dina Zverinski, Ivor Rendulic, Elahe Vedadi, Florian Hasler, Luka Rimanic, Marina Boia,
    Ivan Budiselic, Ben Feinstein, Mathias Bellaiche, Tom Sheffer, Jan Freyberg, Jeremy Ratcliff,
    Ottavia Bertolli, Katherine Chou, Avinatan Hassidim, Burak Gokturk, Amin Vahdat, Yuan Guan,
    Vikram Dhillon, Eeshit Dhaval Vaishnav, Byron Lee, Tiago R. D. Costa, José R. Penadés, Gary Peltz,
    Yossi Matias, James Manyika, Demis Hassabis, Yunhan Xu, Pushmeet Kohli, Annalisa Pawlosky,
    Alan Karthikesalingam, and Vivek Natarajan. Accelerating scientific discovery with Co-Scientist.
    Nature, 655(8122):487–496, July 2026. ISSN 1476-4687. doi: 10.1038/s41586-026-10644-y.
    URL https://doi.org/10.1038/s41586-026-10644-y.

69. The UniProt Consortium. UniProt: the universal protein knowledgebase in 2025. Nucleic Acids
    Research, 53(D1):D609–D617, 2025. doi: 10.1093/nar/gkae1010. URL https://doi.org/
    10.1093/nar/gkae1010.
70. H. M. Berman, J. Westbrook, Z. Feng, G. Gilliland, T. N. Bhat, H. Weissig, I. N. Shindyalov,
    and P. E. Bourne. The Protein Data Bank. Nucleic Acids Research, 28(1):235–242, 2000. doi:
    10.1093/nar/28.1.235. URL https://doi.org/10.1093/nar/28.1.235.

71. Carolyn E. Lipscomb. Medical Subject Headings (MeSH). Bulletin of the Medical Library Associa-
    tion, 88(3):265–266, 2000. ISSN 0025-7338. URL https://pubmed.ncbi.nlm.nih.gov/
    10928714/.
72. Kaylin Bugbee, Deborah Smith, Stephanie Wingo, and Emily Foshee. The art of scientific
    curation. Eos, 104, 2023. doi: 10.1029/2023EO230201. URL https://doi.org/10.1029/
    2023EO230201.
73. Stephanie Wingo, Deborah Smith, Carson Davis, Shelby Bagwell, Heidi Mok, Edward Keeble,
    Tammo Feldmann, Anthony Lukach, Alice Ruehl, Camille Woods, Ashlyn Shirey, Elijah Walker, and
    Rahul Ramachandran. An introduction to NASA’s Catalog of Archived Suborbital Earth Science In-
    vestigations (CASEI). In EGU General Assembly 2023, 2023. doi: 10.5194/egusphere-egu23-3686.
    URL https://doi.org/10.5194/egusphere-egu23-3686.




                                                                                                   18

## Page 19

Accurate Scientific Dataset Curation with Gemini



Appendix A: Benchmark Details

Table 3 | Curator benchmark extraction schemas and programmatically graded fields. Unless noted
otherwise, predictions are scored via F1 using 1-to-1 matching per record.

Benchmark                Data Collected & Schema                                            Graded Fields

DeNovoDB 44              De novo human germline variants (12 fields): PubmedID,             Gene, Chr, Position,
                         SequenceType, PrimaryPhenotype, Gene, Chr, Position,               PrimaryPhenotype (set F1; rows with
                         DeNovo, Variant, GenomeBuild, FunctionClass,                       DeNovo false/0 excluded).
                         FamilyValidation, ModelOrganismValidation.
Enzyme Kinetics 45       Enzyme catalytic kinetics and conditions (15 fields): pmid,        kcat, km, kcat_km, and pmid (when in
                         enzyme (+ enzyme_full, enzyme_preferred,                           GT).
                         viable_ecs), organism, substrate
                         (+ substrate_full), kcat, km, kcat_km, temperature,
                         pH, mutant, src.
Plant NLR 46             Validated plant NLR immune receptors from Ref PlantNLR (5          sequence (exact normalized set F1).
                         fields): id, pmid, sequence (amino-acid string), structure,
                         subclass.
Forest Carbon 47         Plantation aboveground carbon stocks (13 fields): Site_name,       Species, Country, Stand_age,
                         Country, Latitude, Longitude, Species, Stand_age,                  AGC_Mg_ha,
                         AGC_Mg_ha, Measurement_type,                                       Converted_from_biomass (+ Paper
                         Converted_from_biomass, Accumulation_rate,                         in multi-paper mode).
                         Prior_land_use, Plot_area_ha, Measurement_year
                         (+ Paper in bulk).
Water Demand             Residential water income elasticities and moderators (42 fields): incomeelasticity, standarderror
Elasticity 48            incomeelasticity, standarderror, tvalue,                          (or tvalue), plus reference in
                         inverseofstandarderror, reference,                                multi-paper mode.
                         publicationyear, published, estimateid, plus 34 price,
                         tariff, data, control, estimator, and region flags.
Labor Skill              Skilled–unskilled labor substitution elasticities (23 fields):     Estimate, StandardError, plus
Substitution 49          Estimate, StandardError, EstimateForm,                             StudyCitation/PublicationYear in
                         StudyCitation, PublicationYear, IsPublished,                       multi-paper mode.
                         TopJournal, CountryOrRegionRaw, MedianDataYear,
                         ManufacturingSector, plus 13 data, estimator, FE, and
                         control flags.
MeOx Nanoparticles 50    Metal oxide nanoparticle in vitro cytotoxicity systems (10 fields): NanoparticleName, Assay, CellName,
                         NanoparticleName, CoreSize, HydrodynamicSize,                       CoreSize, ExposureTime, plus
                         SurfaceCharge, Assay, CellName, CellSpecies,                        SourceDOI/PMID in multi-paper mode.
                         ExposureTime, ToxicityClassification, SourceDOI.
Ionic Liquids 51         Ionic liquid cytotoxicity assays (8 fields): IonicLiquidName,      MolecularFormula,
                         MolecularFormula, MolecularWeight, Assay,                          MolecularWeight, Assay, CellName,
                         CellName, ExposureTime, CationCategory, SourceDOI.                 ExposureTime, plus SourceDOI in
                                                                                            multi-paper mode.
Crystallography COD 52   Crystal structures and unit-cell parameters from COD (10           Cell_a, Cell_b, Cell_c, Alpha, Beta,
                         fields): Formula, SpaceGroup, Cell_a, Cell_b, Cell_c,              Gamma, Volume, plus DOI in multi-paper
                         Alpha, Beta, Gamma, Volume, DOI.                                   mode.
Superconductor 𝑇 53𝑐     Superconducting critical temperatures (𝑇𝑐 > 0 K) and conditions    Formula, Tc_K (> 0), Pressure_GPa,
                         (9 fields): Formula, Tc_K, Origin, Pressure_GPa,                   MagneticField_T, plus Source in
                         MagneticField_T, SampleForm, Mechanism, Where,                     multi-paper mode.
                         Source.
NASA Exoplanet 54        Confirmed exoplanets and adopted orbital/mass solutions (8         PlanetName, HostName,
                         fields): PlanetName, HostName, DiscoveryMethod,                    DiscoveryMethod, OrbitalPeriod,
                         DiscoveryYear, OrbitalPeriod, OrbitalPeriodUnit,                   PlanetMass, plus JournalCitation in
                         PlanetMass, JournalCitation.                                       multi-paper mode.
ERA Agriculture 55       Agronomic practice-vs.-control trial comparisons (15 fields):      Country, Product.Simple, PrName,
                         Country, Site.ID, Latitude, Longitude, Site.Type,                  Out.SubInd, Units, MeanC, MeanT,
                         Product.Simple, PrName, Out.SubInd, Units, MeanC,                  plus Code/DOI in multi-paper mode.
                         MeanT, C.Descrip, T.Descrip, Rep, M.Year.



Appendix B: Prompts


                                                                                                                                  19

## Page 20

Accurate Scientific Dataset Curation with Gemini



Prompt 1: V. subterranea Prompt
Execute an end-to-end literature discovery, genetic association curation, and comparative genomics workflow for
legume cookability, hard-to-cook (HTC) defect, hydration, flavor, texture, and seed quality traits across Bambara
groundnut (Vigna subterranea) and related Fabaceae legumes (Vigna unguiculata, Vigna radiata, Vigna mungo, Vigna
angularis, Phaseolus vulgaris, Cicer arietinum, Lens culinaris, Cajanus cajan, Pisum sativum, Vicia faba, Arachis hypogaea,
Glycine max), translating comparative legume findings to Bambara groundnut (Vigna subterranea).

Part 1: Systematic Literature Search & Study Selection
Step 1.1: Multi-Query Literature Search Across Databases
Execute a series of structured boolean searches across PubMed, Europe PMC, and OpenAlex that require all three of
the following components:
1. Target Taxon Component (Bambara Groundnut & Related Fabaceae Legumes):
   • Target species: Vigna subterranea (Bambara groundnut)
   • Related Vigna and Fabaceae legumes: Vigna unguiculata (cowpea), Vigna radiata (mung bean), Vigna mungo
     (black gram), Vigna angularis (adzuki bean), Phaseolus vulgaris (common bean / dry bean), Cicer arietinum
     (chickpea), Lens culinaris (lentil), Cajanus cajan (pigeon pea), Pisum sativum (field/garden pea), Vicia faba
     (faba bean), Arachis hypogaea (peanut / groundnut), and Glycine max (soybean).
2. Target Phenotype / Biochemical Mechanism Component:
   • Cooking & thermal softening: "cooking time", "cookability", "hard-to-cook", "HTC", "easy-to-cook",
      "cooking quality", "canning quality", "cotyledon texture", "seed hardness", "softening".
   • Hydration & seed coat traits: "water uptake", "water absorption", "hydration capacity", "imbibition",
      "swelling index", "seed coat permeability", "seed coat postharvest darkening", "seed coat
      perception".
   • Cell-wall & biochemical mechanisms: "pectin methylesterase", "PME", "pectin", "middle lamella",
      "phytic acid", "phytate", "calcium-pectate", "cell wall" AND ("cooking" OR "hard-to-cook").
   • Cooked seed sensory & nutritional quality co-mapped with cooking time: "flavor", "texture", "sensory",
      "seed weight", "seed size", "seed dimensions", "protein", "iron", "zinc" (in studies that also measure
      cooking time or hydration).
3. Mandatory Genetic / Molecular Association Component:
   • Every search query MUST require genetic mapping or molecular association terms: ("QTL" OR "quantitative
      trait loci" OR "GWAS" OR "genome-wide association" OR "candidate gene" OR "linkage mapping"
      OR "genetic mapping" OR "SNP" OR "SSR" OR "transcriptome" OR "RNA-seq" OR "differential
      expression")

Required Search Sweep Categories
Run distinct search queries covering at least these cohorts:
• Cohort A (Bambara Groundnut & Vigna Species Genetics): ("Vigna subterranea" OR "Bambara groundnut"
  OR "Vigna unguiculata" OR "cowpea" OR "Vigna radiata" OR "mung bean" OR "Vigna mungo" OR
  "Vigna angularis") AND ("cooking time" OR "cookability" OR "hard-to-cook" OR "hydration" OR
  "water uptake" OR "water absorption" OR "seed hardness" OR "texture") AND ("QTL" OR "GWAS" OR
  "candidate gene" OR "linkage mapping" OR "SNP" OR "SSR" OR "RNA-seq")
• Cohort B (Fabaceae Legume QTL / Linkage Mapping for Cooking, Hydration & Sensory Qual-
  ity):      ("Vigna" OR "Phaseolus vulgaris" OR "common bean" OR "dry bean" OR "Cicer arietinum"
  OR "chickpea" OR "Lens culinaris" OR "lentil" OR "Cajanus cajan" OR "pigeon pea" OR "Pisum
  sativum" OR "Arachis hypogaea" OR "Glycine max") AND ("cooking time" OR "cookability" OR
  "water absorption" OR "water uptake" OR "flavor" OR "texture" OR "seed coat") AND ("QTL" OR
  "RIL" OR "linkage map")
• Cohort C (Legume GWAS + Multi-Omics / RNA-Seq for Seed & Cooking Traits): ("Vigna subterranea" OR
  "Vigna" OR "Phaseolus vulgaris" OR "common bean" OR "Cicer arietinum" OR "Lens culinaris" OR
  "Pisum sativum" OR "Glycine max") AND ("cooking time" OR "water absorption" OR "seed traits"
  OR "flavor" OR "texture") AND ("GWAS" OR "genome-wide association") AND ("candidate gene" OR
  "RNA-seq" OR "SNP")
• Cohort D (Transcriptomic & Cell-Wall / PME Mechanisms of the Hard-to-Cook Defect Across Legumes):
  ("Vigna subterranea" OR "Vigna" OR "Phaseolus vulgaris" OR "common bean" OR "legume") AND
  ("hard-to-cook" OR "cooking time" OR "fast-cooking") AND ("pectin methylesterase" OR "PME" OR




                                                                                                                              20

## Page 21

Accurate Scientific Dataset Curation with Gemini


  "cell wall" OR "phytic acid") AND ("transcriptome" OR "RNA-seq" OR "differentially expressed"
  OR "candidate gene" OR "qRT-PCR")

Step 1.2: Study Inclusion & Exclusion Criteria
Deduplicate discovered papers by DOI / PMCID / PMID and save the candidate manifest to bambara_outputs/
discovered_sources.json. Filter papers using these strict rules before full curation:
• INCLUDE only primary research articles on Vigna subterranea or related Fabaceae legumes that:
  1. Have full-text PDF/XML (and any referenced supplementary tables) accessible, AND
  2. Report explicit genetic or molecular associations linked to measured phenotypes—specifically:
      – QTL mapping records (with locus names, linkage groups/chromosomes, peak/flanking markers, LOD scores,
        PVE, or additive effects),
      – GWAS marker-trait associations (with SNP/marker IDs, chromosomes/positions, p-values, PVE, and/or
        co-located candidate genes), or
      – Candidate genes / differentially expressed genes (DEGs) directly contrasted between fast-cooking vs.
        slow-cooking / hard-to-cook lines (with gene locus IDs such as Vigun.*, Phvul.*, PHAVU_*, Glyma.*, Vr.*,
        etc., fold-changes, or qRT-PCR validation).
• EXCLUDE:
   – Narrative review articles or meta-analyses without primary mapping tables.
   – Purely food-science, processing, or multi-variety physicochemical profiling papers that contain zero genetic
     markers, QTLs, GWAS peaks, or gene IDs.
   – Papers whose full text is paywalled/inaccessible.

Part 2: Universal Extraction & Table-Parsing Rules

Step 2.1: Output TSV Schema (bambara_outputs/genetic_associations.tsv)
Write a unified tab-separated dataset bambara_outputs/genetic_associations.tsv (along with per-paper JSON files
in bambara_outputs/extracted_annotations/) with these exact 41 column headers in order: Source ID, Source
Title, License, Permissive License, Species, Common Name, Family, Taxon ID, Variety, Cultivar, Association
Type, Trait Name, Trait Value, Trait Units, Ontology ID, Ontology Name, Locus Name, Gene Symbol, Gene
ID, Marker Name, Marker Type, Marker Alleles, Linkage Group, Chromosome, Position cM, Interval Start
cM, Interval End cM, Flanking Markers, LOD Score, PVE, Additive Effect, P-value, Mapping Population,
Population Type, Population Size, Method, Software, Context, Page Number, Reference, Cooking Related

Step 2.2: Universal Structural & Formatting Rules (Apply to Every Paper)

1. Taxonomic Standardization:
   • Resolve each studied legume to its canonical Latin binomial Species (e.g., Vigna subterranea, Vigna
     unguiculata, Vigna radiata, Vigna mungo, Vigna angularis, Phaseolus vulgaris, Cicer arietinum,
     Lens culinaris, Cajanus cajan, Pisum sativum, Arachis hypogaea, Glycine max), lowercase Common
     Name (e.g., bambara groundnut, cowpea, mung bean, common bean), Family (Fabaceae), and NCBI Taxon
     ID (e.g., 115715, 3917, 3916, 3915, 3914, 3885).
   • Record the article’s License (e.g., CC BY 4.0) and Permissive License (True/False).
2. Grouped / Hierarchical Multi-Row Table Forward-Filling (CRITICAL):
   • Many genetics papers and supplementary Excel workbooks format QTL or GWAS tables as grouped multi-
     row blocks, where parent columns (Locus Name / QTL ID, Trait Name, Chromosome, peak Marker Name,
     physical interval, LOD Score, P-value, PVE, Additive Effect) appear only on the first row of a block, while
     subsequent continuation rows have blank leading cells and list individual candidate genes (Gene ID, Gene
     Symbol, functional annotation) or multiple environments/sub-peaks within that QTL.
   • Whenever parsing any PDF table, Word table, or Excel sheet with blank leading cells on continuation rows,
     you MUST programmatically forward-fill (carry forward) the parent Locus Name, Trait Name, Chromosome,
     Marker Name, and statistical columns down across all continuation rows in that group before emitting records.
     Every candidate gene row must retain its complete parent QTL/marker/trait context.
3. Co-Location of QTL, Marker, and Candidate Gene on the Same Row:
   • Whenever a QTL (Locus Name), lead/peak/flanking marker (Marker Name), and candidate gene (Gene ID
     and/or Gene Symbol) are reported together for a trait in the same table group or text passage, populate Locus
     Name, Gene ID, Gene Symbol, and Marker Name together on the SAME row.
   • Do NOT split a QTL record and its associated peak marker or candidate gene into separate partial rows unless




                                                                                                                     21

## Page 22

Accurate Scientific Dataset Curation with Gemini


      the source reports a marker/QTL with zero candidate genes (or a candidate gene with no mapped QTL/marker).
   • If a single table row lists comma-separated traits for a locus/gene, unroll them into one row per trait while
      keeping all other locus/marker/gene fields identical.
4. Verbatim Genetic Identifiers & Clean Gene Symbols:
   • Extract Locus Name, Marker Name, Gene ID (e.g., Vigun01g..., Phvul.001G..., PHAVU_001G...,
      Glyma.01G...), and Gene Symbol verbatim as written in the source tables. Never invent or alter locus/marker
      codes.
   • Keep Gene Symbol strictly to the gene symbol itself: do not append parenthetical ortholog descriptions
      (e.g., (ortholog: Arabidopsis DA1)) or enzyme prose into Gene Symbol; place functional descriptions,
      annotations, and ortholog notes in Context.
   • Strip table section subheaders or category divider rows (e.g., "Pectin methyl esterases", "Pectin methyl
      esterase inhibitors", "Combined analysis"): never emit a table section header as a Gene ID, Gene Symbol,
      or Locus Name.
5. Comprehensive Multi-Trait Extraction & Canonical Trait Naming:
   • In any study that maps cooking time, hydration, texture, or sensory quality alongside additional seed
      quality, morphological, nutritional, or agronomic traits (such as 100-seed weight, 25-seed weight, Seed
      length, Seed width, Seed area, Seed length/seed width ratio, Coat proportion, Water absorption,
      water_uptake_percentage, Crude protein, Seed yield, Seed Coat Lightness L*, Seed Coat Redness
      a*, Seed Coat Yellowness b*, seed_coat_postharvest_non_darkening, Total flavor intensity, Beany
      intensity, Vegetative intensity, Earthy intensity, Starchy intensity, Sweet intensity, Bitter
      intensity, Seed-coat perception, Cotyledon texture), extract 100% of reported genetic asso-
      ciations across all measured traits and all table sheets, setting Cooking Related = True for
      cooking/hydration/texture/sensory/seed-coat traits and False for non-cooking agronomic traits.
   • Always expand bare trait abbreviations in table headers (e.g., CT, WU, WA, SW, SL, SDW, SA, CP, SY) into their full
      descriptive trait names as defined in the paper’s text/footnotes, paired with canonical Trait Units (min, %, g,
      mm, mm^2, ratio, kg/ha, scale, BLUP, CIELAB, log2FC, etc.).
6. Strict Phenotypic Filtering & Universal Exclusions (Zero Noise):
   • No Generic Assay Labels as Trait Name: Every row in genetic_associations.tsv must name a specific
      biological or seed-quality trait. NEVER populate Trait Name with generic assay or section labels such as
      gene_expression, differentially expressed genes, RNA-seq, transcriptomics, seed_characteristics,
      or seed_development. When extracting transcriptomic candidate genes or top DEGs that directly contrast
      fast-cooking vs. hard-to-cook lines, set Trait Name to the contrasted phenotype (cooking_time / Cooking
      Time).
   • No Unlinked Genome-Wide Inventories or Uncontrasted DEG Dumps:
       – If a supplementary table lists a genome-wide inventory of all homologous genes in a gene family (e.g.,
         all PME/PMEI homologs in the genome regardless of expression or trait association), do NOT extract the
         unassociated inventory; extract only the subset of genes that are statistically differentially expressed in
         the cooking/HTC contrast, located in mapped QTL/GWAS intervals, or experimentally validated (e.g., via
         qRT-PCR or top-DEG ranking for the trait contrast).
       – If a supplementary table lists thousands of raw developmental-stage DEGs (e.g., stage D2 vs. D1 across seed
         development) without a cooking-time or phenotypic contrast, or lists every background physical gene in a
         chromosomal window that the authors did not designate as a trait candidate gene, exclude those rows.
   • No Non-Genetic Summary Tables: Do not extract phenotypic correlation matrices, ANOVA mean-square
      tables, PCA eigenvalues, or cultivar/parental phenotypic mean tables that lack genetic markers, QTLs, or gene
      IDs into genetic_associations.tsv.

Part 3: Ontology Standardization & Verification

1. Ontology Mapping:
   • Map extracted Trait Name values to standard Crop Ontology (CO_366 Bambara groundnut, CO_337 cowpea,
     CO_320 common bean, etc.), FoodOn (FOODON), or CDNO terms, populating Ontology ID and Ontology Name
     (or NA if no exact match exists).
2. Quality & Completeness Verification:
   • Verify that every extracted record is grounded in local PDF/supplement files and audit bambara_outputs/
     genetic_associations.tsv to confirm:
      – Zero rows have generic non-phenotypic Trait Name values (gene_expression, RNA-seq,
        seed_characteristics, etc.).




                                                                                                                           22

## Page 23

Accurate Scientific Dataset Curation with Gemini


      – Zero rows have table section headers in Gene ID, Gene Symbol, or Locus Name.
      – Every candidate gene extracted from a grouped QTL/GWAS table has its forward-filled Trait Name, Locus
        Name, Chromosome, and peak Marker Name co-located on the same row.
      – All sheets and all traits of multi-trait QTL/GWAS tables are completely represented without duplicate rows.

Part 4: Comparative Synteny & Homology Mapping to Bambara Groundnut (Vigna subterranea) &
Report

1. Sequence & Domain Retrieval:
   • Fetch protein/CDS sequences and conserved domain annotations for the curated legume cooking-time, water-
      absorption, seed-coat, and cell-wall/PME/PMEI candidate genes (Vigun.* / Phvul.* / PHAVU_* / Glyma.*,
      etc.).
2. Homology & Comparative Synteny Mapping to Bambara Groundnut:
   • Identify high-confidence Bambara groundnut (Vigna subterranea) orthologs and conserved syntenic regions
      across the curated Fabaceae candidate genes and QTL intervals via protein sequence similarity search and
      multiple sequence alignment (and, if accessible in the workspace, against the Vigna subterranea 2024 NECAT
      reference genome assembly and GFF3/FASTA annotations at [FILEPATH]).
   • Save the comparative ortholog and synteny table to bambara_outputs/bambara_synteny_mapping.tsv.
3. Final Scientific Report:
   • Generate a comprehensive report at bambara_outputs/final_report.md detailing:
       – Summary of discovered and curated studies, Fabaceae species coverage, QTLs, GWAS loci, and candidate
         genes.
       – Conserved molecular and physiological pathways governing legume cooking time and the Hard-to-Cook
         (HTC) defect (pectin methylesterases and PME inhibitors, middle-lamella pectin esterification, phytate–
         cation–pectin chelation, seed-coat permeability/proanthocyanidins, and sensory/texture loci).
       – Prioritized Vigna subterranea candidate genes and syntenic intervals for marker-assisted selection in Bambara
         groundnut breeding programs.




                                                                                                                         23
