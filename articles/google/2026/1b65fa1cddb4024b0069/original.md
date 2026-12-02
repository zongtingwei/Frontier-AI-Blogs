# Checking Scientific Citations with Antigravity

Source: https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_checking_scientific_citations_with_antigravity.pdf

## Page 1

2026-11-30



Checking Scientific Citations with Antigravity
Johannes Welbl*,1 , Taylan Cemgil*,1 , Anoushka Mazumdar1 , Mouad Naciri1 and Pushmeet Kohli1
* Equal contributions, 1 Google DeepMind




Scientific citations act as a fundamental mechanism for knowledge attribution and credit assignment in
science. LLMs are increasingly used as part of paper manuscript editing—often in uncritical ways—which
has led to a proliferation of low-quality, unchecked references in the more recent scientific literature.
These citations can be either partly or entirely hallucinated; claims attributed to cited works can be out-
of-context or misattributed. On the other hand, individually checking references is both time-consuming
and cumbersome, and thus often overlooked. In this work, we describe a scientific citation checking skill,
citation-checker, for Antigravity. The system parses scientific references from a given input text,
searches for matches in known literature databases and the web, and flags minor and major mismatches.
In addition, the skill identifies claims attributed to the cited works, downloads those where possible,
and runs an entailment check of those claims against the cited work’s content. The skill comes with a
dedicated UI to interactively explore attributed claims in both their original context and with the text
that supports them, across both cited and citing paper PDFs.


Introduction
Generative AI has progressed rapidly, transforming existing scientific workflows and enabling new
modes of scientific research (Gottweis et al., 2026). AI systems are already used extensively across
many stages of the research process: ideation and hypothesis generation (Gottweis et al., 2026;
Si et al., 2024), mapping research areas (González-Márquez et al., 2024), literature review (Asai
et al., 2026; Skarlinski et al., 2024), coding and optimisation (Li et al., 2022; Novikov et al., 2025;
Romera-Paredes et al., 2023), experimental protocol design (Huang et al., 2025), peer review (Zhu
et al., 2025), auditing scientific outputs against reporting guidelines (Forero et al., 2025; Tu et al.,
2026), verifying the existence and relevance of citations (Press et al., 2024; Sakai et al., 2026; Shi
et al., 2026; Walters and Wilder, 2023), and evaluating the logical entailment of claims (Vladika and
Matthes, 2023; Wadden et al., 2020; Yue et al., 2023).
    Used well, AI can act as a “cognitive multiplier” that both accelerates and improves the research
process. However, when generated artefacts become abundant, the primary constraint on scientific
progress shifts from the ability to create to the ability to verify validity. Historical proxies for quality—
such as publication length, polished English prose, or structural complexity—lose much of their
signalling power, shifting the burden squarely onto verification. Arguably, this makes the ability to
rigorously interrogate, falsify, and validate research outputs just as important as the ability to write
scientific prose or generate code.
    To scale scientific validation in an era of generative abundance, we somewhat paradoxically still
need to leverage AI within validation workflows, focusing on aspects of scientific writing that admit
objective scrutiny. Scientific citations are a natural starting point. In scientific communication, refer-
encing prior literature serves a dual purpose: it situates new work within the scholarly conversation
by identifying gaps, controversies, or unexplored questions, and it establishes credibility by grounding
the investigation in established theories, methodologies, and findings. Yet curating and checking
citations manually requires considerable effort, and uncritical AI assistance has made fabricated
references and out-of-context attributions increasingly prevalent.



Corresponding author(s): {welbl, taylancemgil}@google.com
© 2026 Google DeepMind. All rights reserved

## Page 2

Checking Scientific Citations with Antigravity



A: Matched reference details                            B: Attributed claim in citing PDF




Figure 1 | UI overview of the citation-check-viewer sidecar for an example citation check run.
A: After parsing all references in the citing manuscript, matching records for each cited work (here
Fallahpour et al., 2025) are retrieved from scholarly databases (CrossRef, OpenAlex) and the web,
displaying an attribute-level metadata comparison and flagging discrepancies (e.g., a minor journal
inconsistency between the cited arXiv preprint and the published NeurIPS proceedings). B: Claims
attributed to each cited paper are distilled from their citation context, highlighted directly in the
citing paper PDF, and verified for factual support against the cited work’s full text (here marked
Supported for Fallahpour et al., 2025).

Building a Citation Checker

To streamline this process, we implement our citation checker as a practical skill on the agentic
Antigravity platform (Figure 1). Rather than building a monolithic “citation-checker” autorater,
our guiding principle is transparency: we decompose complex citation verification into atomic,
well-defined primitives that are easier to inspect, test, and calibrate:

  1. Parsing
        • Scientific Citation Extraction: Isolating in-text citations and parsing the bibliographic
          metadata of each referenced work.
  2. Existence check
        • Citation Matching: Checking the existence and metadata consistency of each extracted
          reference against scholarly databases and the web.
  3. Claim check
        • Attributed Claim Identification: Distilling in-text citation contexts into self-contained,
          verifiable claims attributed to each reference, alongside relevant background context.
        • Attributed Claim Verification: Determining whether each attributed claim is logically
          supported by the matched source material.

Breaking validation into simpler operations creates a verification pipeline in which each step remains
manageable for human evaluation, mirroring the engineering principle of building high-reliability
systems from lower-reliability components. This decomposition enables precise calibration: we
can statistically measure the performance of a claim extractor or an entailment engine in isolation
to understand where each component succeeds and fails. Moreover, surfacing each primitive’s
intermediate outputs and evidence makes the entire verification process auditable rather than a “black
box”.

                                                                                                    2

## Page 3

Checking Scientific Citations with Antigravity



Problem Setting

We want to evaluate unstructured scientific text—written by a model, a human author, or a collabora-
tive workflow—that puts forward technical claims backed by bibliographic references. Even within a
short, fluent passage, distinct failure modes across reference existence, attribution scope, and factual
entailment frequently co-occur. An illustrative excerpt from a scientific response is shown below:

  Excerpt. To accelerate structure-based kinase inhibitor screening, deep learning methods such as AlphaFold
  predict 3D protein coordinates from multiple sequence alignments (MSAs) with near-experimental atomic
  accuracy (Jumper et al., 2021). Single-sequence protein language models such as ESMFold remove the
  MSA requirement, enabling order-of-magnitude faster inference while outperforming AlphaFold2 on
  multi-chain protein–RNA complexes (Lin et al., 2022). More recently, equivariant diffusion refiners have
  resolved conformational ensembles directly from unaligned cryo-EM micrographs (Evans et al., 2024).

  References.

  Evans, R., Doe, J., & Jumper, J. (2024). Equivariant cryo-EM ensemble refinement with score-based folding
      networks. Nature Methods, 21, 412–425. https://doi.org/10.1038/s41592-024-09999-x
  Jumper, J., Evans, R., Pritzel, A., et al. (2021). Highly accurate protein structure prediction with AlphaFold.
      Nature, 596, 583–589. https://doi.org/10.1038/s41586-021-03819-2
  Lin, Z., Akin, H., Rao, R., et al. (2022). Evolutionary-scale prediction of atomic-level protein structure with a
      language model. Science, 379(6637), 1123–1130. https://doi.org/10.1126/science.ade2574


   Applying our four verification primitives to this excerpt surfaces three qualitatively different
outcomes:

   • Valid reference and entailed claim (Jumper et al., 2021):
     Citation Matching resolves Jumper et al. (2021) cleanly in CrossRef and OpenAlex (CORRECT).
     Attributed Claim Identification separates the citing passage’s motivating framing (“kinase inhibitor
     screening”, which is not attributed to Jumper et al., 2021) from the unambiguous assertion
     attributed to it (“AlphaFold predicts 3D protein coordinates from MSAs with near-experimental
     atomic accuracy”), retaining the acronym definition (MSA) as general context, and Attributed
     Claim Verification confirms it as SUPPORTED against the full text.
   • Existing paper with minor metadata drift and overstated attribution (Lin et al., 2022):
     Citation Matching matches the real Science paper via its DOI and title/authors while flagging a
     one-year preprint-to-publication discrepancy (MINOR_INCONSISTENCY; 2022 cited vs. 2023
     published). Decomposing the attributed assertions, however, shows that while removing the MSA
     requirement for order-of-magnitude faster inference is SUPPORTED, outperforming AlphaFold2
     on multi-chain protein–RNA complexes is INCONCLUSIVE (unsupported by the cited work,
     which models protein sequences rather than RNA complexes)—a misattribution that purely
     bibliographic checks miss.
   • Potential reference hallucination (Evans et al., 2024): Citation Matching flags Evans et al.
     (2024) as MAJOR_INCONSISTENCY: although it combines some real researchers in the field
     and a real venue (Nature Methods), its DOI does not resolve and no matching work exists in
     CrossRef, OpenAlex, or on the web, so downstream full-text claim checking is skipped.


Related Work
Several works have documented the potential for LLMs to hallucinate scientific references (Walters and
Wilder, 2023), and there has been a conspicuous rise of citation hallucinations temporally coinciding


                                                                                                                      3

## Page 4

Checking Scientific Citations with Antigravity



with growing LLM adoption (Topaz et al., 2026; Zhao et al., 2026). Parametric LLM memory is
imperfectly suited for reliable memorisation of bibliographic information; instead the role of retrieval
for accurate LLM citations is critical—as Asai et al. (2026) point out: “models without any retrieval
often struggle to generate correct citations”. However, even with search available, models can still rely
on parametric knowledge (Rao and Callison-Burch, 2026). Where search records are incomplete, the
risk for partial hallucinations remains and gaps can be filled erroneously.
    Citation analysis and classification has been the focus of efforts in the past to categorise different
types of intent and function of citations (Cohan et al., 2019; Nambanoor Kunnath et al., 2022;
Pride and Knoth, 2020; Teufel et al., 2006), which can enable larger-scale automated analyses of
citation practices across an entire field, as well as documenting changes in citation dynamics over
time (Jurgens et al., 2018). One important lesson from this work is that not all scientific citations
are intended as a direct factual backup for a factual claim, but claims about the cited work are
nevertheless woven into the citation context, often in implicit ways. This motivates the need for a
sufficiently flexible framework to identify aspects and claims attributed to the cited work, which the
attributed claim identification component in our skill addresses.
   Checking claims against trusted sources closely resembles the natural language inference (NLI)
(Bowman et al., 2015) and fact checking (Thorne et al., 2018) tasks, increasingly mature NLP problems
with dedicated variants focusing on the scientific domain, e.g. Wadden et al. (2020). We adopt the
general NLI framework in this skill, but differ from the open-ended fact checking variant in that we
know the source (the cited paper), in that we combine it with citation metadata checking, and in that
we tailor it to the context of citations specifically.
    This citation checker follows an approach similar to Li et al. (2026), who extend their system
to papers that are not directly accessible by relying on indirect information about cited works. Our
approach is conceptually simpler, leaving out fact checks for papers that are inaccessible. Like their
work, we use NLI to determine relevant support, and we focus on identifying suitable attributed
claims via a dedicated evaluation.


System Overview
We implement the citation checker as a modular agentic skill (citation-checker) paired with
a dedicated interactive sidecar user interface (citation-check-viewer) inside the Antigravity
environment. A central design principle of the skill is hybrid orchestration: deterministic Python scripts
handle document preprocessing, parallel chunked parsing, rate-limited bibliographic API queries,
programmatic attribute matching, hierarchical sentence indexing, and JSON Schema enforcement,
while targeted LLM calls and agentic web tools are reserved for tasks requiring semantic judgement—
such as resolving formatting ambiguities across bibliographic records, locating non-indexed preprints
on the web, decomposing citation contexts into self-contained claims, and evaluating textual entail-
ment. To keep the agent’s conversational context window compact and prevent cross-stage drift,
all intermediate and final outputs are persisted to disk as structured artefacts (extraction.json,
verification.json, and fact_check.json) validated at every stage boundary. Figure 2 illus-
trates the resulting five-stage workflow.


1. Input Parsing and Claim Extraction. The pipeline accepts either a PDF document (a full
manuscript or standalone reference list) or raw Markdown/plain text. Text inputs are processed
directly without rendering a synthetic PDF, avoiding typographic ligature substitutions that can
degrade downstream title queries. For PDF inputs, a programmatic converter extracts page-level text
while recovering embedded PDF hyperlink annotations (such as DOI, arXiv, and ADS URIs) as compact

                                                                                                        4

## Page 5

Checking Scientific Citations with Antigravity




Figure 2 | System architecture of the citation-checker skill in Antigravity. Given a manuscript or
standalone bibliography, the pipeline executes five modular stages communicating through schema-
validated JSON artefacts: (1) input parsing and parallel extraction of bibliography entries and
self-contained attributed claims, (2) cascading reference existence verification across CrossRef,
OpenAlex, and agentic web search, (3) entailment-gated full-text retrieval and hierarchical sen-
tence indexing of cited papers, (4) sentence-tagged natural language inference (NLI) verification
of checkable claims, and (5) deterministic schema validation alongside interactive inspection in the
citation-check-viewer sidecar.

inline Markdown links and stripping layout artefacts (running headers, draft line numbers, and
ORCID blocks). Preserving embedded hyperlink annotations is particularly important for concise or
title-less bibliography formats (such as astronomy journals), preventing the parser from hallucinating
missing identifiers from parametric memory.
    To scale to long manuscripts without output truncation or high latency, extraction is partitioned
into parallel LLM calls: bibliography slices are parsed concurrently into structured reference records
(ref-1, ref-2, . . . , capturing authors, title, venue, year, volume, pages, DOI, URLs, and a coarse
resource type such as paper, book, dataset, software, or blog), while body-text slices are pro-
cessed alongside the bibliography to identify in-text citation contexts and join them deterministically
via line-number anchors. We opted for the extracted attributed claims themselves to be concise
free-text statements rather than strictly extractive spans. In earlier extractive prototypes, raw text
spans frequently appeared out-of-context due to unresolved coreferences, ellipsis, or multi-citation
sentences. Each extracted point is annotated with two boolean flags—unambiguously attributed
(distinguishing assertions genuinely attributed to the cited work from the citing authors’ own framing)
and directly verifiable—and paired with citing-paper general context (capturing acronym definitions,
task setup, and method names) so that downstream entailment checks remain self-contained.


2. Reference Existence and Metadata Verification. Paper-type references are queried concurrently
against CrossRef and OpenAlex using a cascade of retrieval strategies: exact DOI lookup, normalised
title search, title-plus-author queries, bibliographic venue/volume/page queries for title-less citations,
and prefix autocomplete. Candidate records are compared programmatically against the extracted
reference across six fields (title, authors, year, journal, pages, and doi), assigning yes,


                                                                                                        5

## Page 6

Checking Scientific Citations with Antigravity



partial, no, or n/a per attribute. Because purely lexical rules can over-penalise benign scholarly
variations—such as initialised given names, surname/first-name inversions, conference acronyms
(NeurIPS vs. Advances in Neural Information Processing Systems), or one-year shifts between preprints
and archival proceedings—candidates exhibiting initial mismatches undergo a lightweight LLM
re-evaluation pass restricted to the differing fields.
    References that remain unresolved (MAJOR_INCONSISTENCY) after CrossRef and OpenAlex
lookup, as well as non-paper references (SKIPPED, such as software packages, datasets, or techni-
cal blog posts), are handed to an agentic web search fallback. The agent queries the web, fetches
candidate landing pages or PDFs, and verifies that title keywords and the first author’s surname
appear in the retrieved document—preventing false positive matches against third-party papers
that merely cite the target reference—before recording the final verification verdict (CORRECT,
MINOR_INCONSISTENCY, MAJOR_INCONSISTENCY, or SKIPPED) and human-readable discrepancy
notes in verification.json.


3. Entailment Gate, Cited-Paper Retrieval, and Decomposition. Following existence verification,
an entailment-check gate inspects extraction.json to determine whether full-text grounding is
required. When an input contains zero checkable claims (for example, when auditing a standalone
bibliography), Stages 3 and 4 are bypassed directly to Stage 5. Otherwise, a claim-grounding filter
restricts full-text retrieval to verified scientific papers (CORRECT or MINOR_INCONSISTENCY) that
carry at least one unambiguously attributed, directly verifiable claim, avoiding unnecessary downloads
for unverified or background-only references. Eligible papers are fetched in bulk via a unified retrieval
module across OpenAlex open-access links, arXiv, PubMed Central (PMC), publisher PDFs, and verified
web-search downloads, recording explicit provenance (fulltext_source and fulltext_url).
Each retrieved PDF is converted to Markdown and parsed into a cached hierarchical document
structure (title, abstract, and sections → paragraphs → sentences, omitting the cited
paper’s own bibliography). Sentences are rendered in 1-based inorder traversal with patent-style
hierarchical coordinates (section, paragraph, sentence).


4. Attributed Claim Verification (NLI). For each cited paper with available full text, its associated
checkable claims are evaluated in small batches against the coordinate-tagged paper text using a
structured NLI prompt. Each claim is judged independently so that one claim’s verdict cannot sway
another, while the citing manuscript’s general_context is supplied strictly to resolve acronyms
and domain terms rather than establish factual support. The model decomposes each claim into
its constituent assertions and compares them sentence by sentence against the cited paper: if all
non-trivial assertions are entailed, the claim receives SUPPORTED; if any assertion is unsupported,
contradicted, or only partially backed, it receives INCONCLUSIVE (references without accessible full
text are marked NO_FULLTEXT). Crucially, rather than generating free-form evidence excerpts—which
risk subtle paraphrasing or quote fabrication—the model returns integer coordinate tags [section,
paragraph, sentence] (or paragraph-level [section, paragraph] tags when multi-sentence
context is needed) alongside an explanatory rationale; exact verbatim evidence quotes are then
resolved deterministically from the indexed document.


5. Provenance Validation and Interactive Viewer. At every stage transition, a deterministic valida-
tor checks extraction.json, verification.json, and fact_check.json against strict JSON
Schemas, enforcing invariants between field-level match ratings, reference statuses, and required ver-
batim evidence quotes. Finally, the pipeline loads the audit into the interactive citation-check-viewer
sidecar (Figure 1). The sidecar surfaces attribute-level bibliography diffs, claim verdicts, and entail-


                                                                                                       6

## Page 7

Checking Scientific Citations with Antigravity



ment rationales alongside synchronised in-context PDF highlighting across both the citing manuscript
and the cited reference PDFs. For locally stored references initially marked NO_FULLTEXT, users can
drop missing PDFs directly into the viewer, incrementally triggering hierarchical indexing and NLI
claim verification for the newly supplied papers while reusing cached results for the rest of the audit.


Evaluation Experiments
How well does the resulting system perform? We next describe experiments that evaluate its individual
components.


Assessing the Existence Check Against Human Ground Truth

The first major verdict of the system is its existence check. To evaluate these verdicts, we created a
dataset of 969 references, which we extracted from 17 ICLR 2025 papers (accessible via OpenReview)—
8 of which had been flagged by GPTZero (and subsequently rejected by ICLR), while 9 other papers
serve as control papers.
    We annotated ground truth existence labels for these references with model and search assistance,
in a multi-step process.
    In the first step, we obtain the verdict of an earlier system, based on the reference extractor,
OpenAlex and CrossRef search, with programmatic per-attribute comparisons to form a preliminary
verdict. The primary failure case of such a system is its limited coverage; however where we find
direct matches, it serves as a high-precision signal. Second, to complement the shortcomings of this
approach, and to mimic what a human might do in the process of such a check, we instructed an LLM
to use Google Search to determine if the given reference exists. This results in broader coverage, but
can occasionally hallucinate itself. This produces a second preliminary verdict. We then used these
two preliminary verdicts, and proceeded with annotating each individual reference as follows:

  1. References in which both independent algorithmic verdicts were exists were accepted as such,
     without further human check.
  2. References with any disagreement between the two algorithmic verdicts were routed to a human
     annotator.
  3. References in which both algorithmic verdicts were doesn’t exist were also routed to a human
     annotator.

As a consequence, this focused the human annotation effort on difficult, borderline examples. In
total, approximately 250 examples were annotated by a human reviewer. Overall, the dataset has
895 citations marked as exists (acceptable as is identical or only minor mismatches) and 74 as not
exists (major mismatch).
    Annotating borderline examples naturally brings up the question on where to draw the line
between existing and non-existing citations. A substantial number of references come with minor
mismatches that a pedantic check would flag, but which can easily happen to a human author too,
including variations in punctuation, misspellings, omissions of connector words in a title, abbreviations,
variations in spelling ( 𝛽 vs beta), etc. During our annotation, we asked the question: Would a conference
area chair want to see this flagged? This comes with a more liberal understanding for when a mismatch
starts to become problematic—swapped author orders, minor differences in the title, etc. are not
sufficient for flagging such a citation as a potential hallucination. This use case is different from that
of an author who is likely more willing to take a look at lower-level mismatches, hence we show even


                                                                                                        7

## Page 8

Checking Scientific Citations with Antigravity



minor mismatches in the UI. Ultimately, what deserves flagging and what doesn’t strongly depends
on the use case; this evaluation here just presents one possible perspective on this.


Results. The citation checking skill, using Gemini 4 Argon, when executed over the 17 papers tested
5 times each, achieves 90.2% (± 0.7%) precision and 70.1% (± 1.8%) recall, resulting in an 𝐹1 score
of 78.9% (± 1.0%).


Attributed Claim Identification (ACI)
Besides the raw bibliographic details, the citation checker extracts claims attributed to the cited work.
How well are claims and aspects attributed to a cited paper extracted?


Addressing Ambiguous Attribution. Upon inspection of individual citation contexts, we observed
that often there is genuine ambiguity in what exactly is attributed to the cited paper. Consider this
example citation context from Abraham et al. (2015): “Coarse-grained force fields such as MARTINI
[9]”, with the citation “[9]”. Is the “coarse-grained” aspect something that the MARTINI paper states
itself, or is this commentary, interpretation on behalf of Abraham et al.? Cases like these are frequent,
and it is easy to weave interpretative, contextualising commentary on behalf of the citing authors
into the attributed point, but this then includes aspects that are not verifiable any more from the
cited paper alone. This ambiguity thus has important consequences for subsequent NLI checking: a
rigorous NLI prediction might find support for everything else but this “coarse-grained” aspect, and
thus declare the entire claim unsupported by the cited paper. In our annotation, we thus distinguish
two subcategories of attributed points: unambiguously attributed points, and ambiguously attributed
points. Unambiguously attributed claims capture aspects that are definitely attributed to the cited
paper, independent of the reading or interpretation of the citation context; we would consider it a
hallucination or poor citation practice if attributed points like these are not supported by the cited
paper. Ambiguously attributed points, on the other hand, refer to aspects which very well might
be supported by the cited work, but for which the citing context leaves it unclear what the citing
authors intend to attribute. Not finding support for ambiguously attributed points then does not carry
a penalty in the subsequent verification check against the cited paper.


ACI Evaluation Dataset. To measure ACI performance we manually annotated a dataset of attributed
points from 200 random open access citation contexts, sampling equally from 26 research fields in the
OpenAlex taxonomy. During this annotation, we used outputs of an earlier system as a starting point,
which were then manually edited. It was possible to abstain from annotation, and we excluded such
examples, e.g. due to raw text conversion issues, occasional languages other than English, or domain
expertise issues. Overall we observed that even without a particular background in the research
field of the random paper, extracting attributed points is to a large extent feasible: it resembles a
mostly extractive, surface-level task apart from identifying the actual attributions. Most examples
were annotated by a single annotator; for a subset of annotations, a consensus annotation was
determined in direct discussion between the two annotators. Model performance on both subsets
did not substantially differ. Overall, we collected annotations for 200 citations, with a total of 402
attributed points (265 unambiguous, 137 ambiguous).


Results. We use the following metrics to capture the overlap of a given model prediction against
the annotated ground truth: i) groundedness: supportedness of predicted unambiguously attributed


                                                                                                       8

## Page 9

Checking Scientific Citations with Antigravity



points vs. the citing paper text; ii) precision: supportedness of unambiguously predicted attributed
points vs. all ground truth (ambiguously and unambiguously attributed); and iii) recall: supportedness
of unambiguously attributed ground truth points vs. all predictions. We use the NLI system described
in the subsequent section to determine supportedness of one claim by another.
   We run the skill with Gemini 3.8 Flash as default, which obtains 70.6% precision, 81.6% recall,
and 90.4% groundedness in the citing paper. On Gemini 4 Carbon, the skill achieves 74.1% precision,
90.8% recall, and 89.1% groundedness in the citing paper.
    These results show that the predicted claims have substantial overlap with the ground truth claims,
while also substantial headroom remains. The problem of identifying attributed claims is overall
non-trivial. Qualitatively, we observe that model predictions can include into the extracted claims
aspects that are interpretative commentary on behalf of the citing authors, resulting in aspects to
the claim that are not verifiable. Furthermore, models do not always reliably distinguish aspects
in the citing paper from aspects of the cited paper, e.g. erroneously attributing particular method
details from the citing paper to the cited work. As the entailment check is stringent, if a particular
part is not matching between ground truth and prediction, it will count as not supported overall.
The lower precision score compared to the recall reflects a balance towards extracting additional
claims and aspects that were not included in the ground truth. Surfacing these means erring on the
side of checking additional claims rather than omitting claims, at the risk of those claims not always
being unambiguously attributable to the cited paper. Whatever claims are extracted, they are usually
grounded in the citing paper context, with groundedness of 90.4% (Gemini 3.8 Flash) and 89.1%
(Gemini 4 Carbon)—exceeding the inter-rater agreement observed for NLI against cited papers (see
subsequent section).

  ILLUSTRATIVE CITATION CONTEXT                                                 [7] Unambiguously attributed

  …As surface temperatures rise, retreating sea                                    Covers the polar ampliﬁcation
  ice exposes darker ocean water. The resulting                                    phenomenon across high latitudes.
  drop in regional albedo increases solar heat
  absorption, leading to polar ampliﬁcation
  across high latitudes [7] , often linked to                                   [7] Ambiguously attributed
  cascading ice–albedo feedbacks [8]…
                                                                                   Lower regional albedo increases solar
  Target citation: [7] (adjacent citation [8] excluded)                            heat absorption, driving ampliﬁcation.


Figure 3 | Attributed claim identification on an illustrative synthetic citation context (left) targeting
citation [7]. We distinguish points that are clearly and unambiguously attributed to the cited paper
(top right) from points that are ambiguously attributed (bottom right), for which support may exist
in the cited work but cannot be required from the citing context alone. Note also that the adjacent
citation [8] must be kept separate from claims attributed to [7].


Attributed Claim Verification
Annotated Dataset. To assess the claim verification component, we annotated 200 examples of an
attributed claim in its citation context, together with the citing paper. We again selected individual
citation contexts from open access papers, sampling uniformly from 26 research fields in OpenAlex to
obtain a diverse range of writing styles, citation practices and attribution styles. We then annotated
individual attributed claims and selected evidence, together with general context from the citing
paper (e.g. resolving individual acronyms). The annotation task consists of determining whether the


                                                                                                                            9

## Page 10

Checking Scientific Citations with Antigravity



selected cited paper text entails the attributed point, taking into account the general context. During
the annotation, we flag cases in which there is an issue with the extracted claim shown and opt out of
annotating a given example where it is not possible—e.g. due to lack of domain expertise, a language
other than English, etc. We followed a strict interpretation of entailment—if even one aspect in a
claim does not have support, we count it as “not supported”. Annotating 200 examples in this manner,
we observe the resulting overall data distribution to be roughly equal between supported and not
supported. 50 examples are annotated twofold, blindly and independently, on which we observe 85%
agreement.


Results. Gemini 3.8 Flash, prompted with the supportedness checking prompt used in the skill,
achieves a precision of 96.0%, recall of 72.3%, and 𝐹1 of 82.5%. Gemini 4 Carbon achieves 95.1%
precision, 76.2% recall, and 84.6% 𝐹1 . With an accuracy of 86%, this model reaches saturation with
respect to inter-rater agreement. The stronger results on the supportedness task reflect the more
mature nature of NLI as an NLP task compared to attributed claim identification, with long-established
benchmarks and applications, e.g. in fact checking.


Discussion
We see individual model predictions as sufficiently good to be useful, but at the same time—as the
unsaturated performance in the ACI task indicates—also not perfect. Different, and future models will
result in different performance in the individual components. Furthermore, we noted the inherent
ambiguity in determining what exactly is and isn’t attributed to a given cited paper; since citing authors
often provide a layer of interpretative context that might not be supported by the cited work itself (“a
seminal paper”), and the boundaries of this can be blurry. We believe that transparency in each check
is necessary to mitigate these issues. We surface each actual claim that is checked, surface supporting
snippets, provide model-generated entailment rationales, and supply direct attribute-by-attribute
comparisons of the extracted vs. retrieved paper record. Rather than taking the system decisions
at face value, we want to invite users to scrutinise individual outputs and model decisions, to more
actively engage with the material in front of them, and form a critical assessment on each decision
themselves. The skill is not aimed at replacing human assessment of scientific citation practices;
instead it is aimed at enabling it, facilitating a process that is often overlooked and deprioritised
under overall information overload.
    “Why didn’t they cite me?” “They are completely misrepresenting my work!” Citations can be
sensitive, given their role as “currency” in the scientific world and their impact on careers. As a
reflection of if and how researchers are viewed by their peers, they can be of deep personal concern.
Citation practices differ—between fields, across time, and between individual researchers. With the
creation of this skill, we want to facilitate and encourage good practice and help paper readers better
engage with and draw more meaningful connections between works.
    There are important dimensions of citation analysis that are not covered by this tool. First, the
skill does not take into account “intrinsic” quality measures of the cited work, e.g. based on citation
count, peer review status, journal reputability, or other proxy metrics. That is, the skill focuses on
how solid the connection to the cited source is, rather than the selection of high-quality material in
the first place. Second, the citation analysis does not cover potentially existing alternative works with
different takeaways. For example, if one paper estimates the value of a physical constant empirically,
and another paper estimates the same constant again in a different manner, distilling an overall point
from the collection of those works is beyond the citation check presented here: it only focuses on
the supportedness of claims in their citation contexts against the paper that is cited. This limitation


                                                                                                       10

## Page 11

Checking Scientific Citations with Antigravity



extends to the temporal dimension: some cited papers grow obsolete over time and cannot be seen
as representative any more given new evidence. Another key limiting factor of a citation checking
skill is that if a user does not have access to a paper, then the level of the citation check is necessarily
limited. The skill does not work equally well across disciplines, and different research disciplines also
come with different degrees of paper accessibility.
    Finally, we note that what is or isn’t a hallucinated reference is often not the central question;
instead, the question is often what to act on—and this can differ substantially between use cases.
A conference organiser has a different time budget and threshold for flagging partly mismatching
paper records than a conscientious author preparing their work for submission, and this is yet again
different for a consumer of the literature or an LLM agent. We hope the material surfaced in this skill
is versatile enough to cover different use cases, but acknowledge that it will take time and active
trialling to understand how an automated, or semi-automated citation check can fit into existing
practice.


References
M. J. Abraham, T. Murtola, R. Schulz, S. Páll, J. C. Smith, B. Hess, and E. Lindahl. GROMACS: High
 performance molecular simulations through multi-level parallelism from laptops to supercomputers.
 SoftwareX, 1-2:19–25, 2015. ISSN 2352-7110. doi: 10.1016/j.softx.2015.06.001. URL https:
 //www.sciencedirect.com/science/article/pii/S2352711015000059.
A. Asai, J. He, R. Shao, W. Shi, A. Singh, J. C. Chang, K. Lo, L. Soldaini, S. Feldman, M. D’Arcy,
  D. Wadden, M. Latzke, J. Sparks, J. D. Hwang, V. Kishore, M. Tian, P. Ji, S. Liu, H. Tong, B. Wu,
  Y. Xiong, L. Zettlemoyer, G. Neubig, D. S. Weld, D. Downey, W. Yih, P. W. Koh, and H. Hajishirzi.
  Synthesizing scientific literature with retrieval-augmented language models. Nature, 2026. doi:
  10.1038/s41586-025-10072-4.

S. R. Bowman, G. Angeli, C. Potts, and C. D. Manning. A large annotated corpus for learning
   natural language inference. In L. Màrquez, C. Callison-Burch, and J. Su, editors, Proceedings of
   the 2015 Conference on Empirical Methods in Natural Language Processing, pages 632–642, Lisbon,
   Portugal, Sept. 2015. Association for Computational Linguistics. doi: 10.18653/v1/D15-1075.
   URL https://aclanthology.org/D15-1075/.

A. Cohan, W. Ammar, M. van Zuylen, and F. Cady. Structural scaffolds for citation intent classification
  in scientific publications. In J. Burstein, C. Doran, and T. Solorio, editors, Proceedings of the
  2019 Conference of the North American Chapter of the Association for Computational Linguistics:
  Human Language Technologies, Volume 1 (Long and Short Papers), pages 3586–3596, Minneapolis,
  Minnesota, June 2019. Association for Computational Linguistics. doi: 10.18653/v1/N19-1361.
  URL https://aclanthology.org/N19-1361/.

A. Fallahpour, A. Magnuson, P. Gupta, S. Ma, J. Naimer, A. Shah, H. Duan, O. Ibrahim, H. Goodarzi,
  C. Maddison, and B. Wang. BioReason: Incentivizing multimodal biological reasoning within a
  DNA-LLM model. In Advances in Neural Information Processing Systems 38, pages 123695–123722,
  2025. doi: 10.52202/085713-3728.

D. A. Forero, S. E. Abreu, B. E. T. Riveros, and M. H. Oermann. Large language models and the
  analyses of adherence to reporting guidelines in systematic reviews and overviews of reviews
  (PRISMA 2020 and PRIOR). Journal of Medical Systems, 2025. doi: 10.1007/s10916-025-02212-0.

R. González-Márquez, L. Schmidt, B. M. Schmidt, P. Berens, and D. Kobak. The landscape of biomedical
  research. Patterns, 2024. doi: 10.1016/j.patter.2024.100968.

                                                                                                         11

## Page 12

Checking Scientific Citations with Antigravity



J. Gottweis, W.-H. Weng, A. Daryin, T. Tu, P. Sirkovic, A. Myaskovsky, G. Glowaty, F. Weissenberger,
   A. Orlandi, D. Popovici, A. K. Palepu, K. Rong, R. Tanno, K. K. Saab, F. Zhang, J. A. Blum, A. W.
   Carroll, K. Kulkarni, N. Tomašev, D. Zverinski, I. Rendulic, E. Vedadi, F. Hasler, L. Rimanić, M. Boia,
   I. Budiselic, B. Feinstein, M. M. J. Bellaiche, T. Sheffer, J. Freyberg, J. Ratcliff, O. Bertolli, K. Chou,
   A. Hassidim, S. B. Gokturk, A. Vahdat, Y. Guan, V. Dhillon, E. D. Vaishnav, B. Lee, T. R. D. Costa,
   J. R. Penadés, G. Peltz, Y. Matias, J. Manyika, D. Hassabis, Y. Xu, P. Kohli, A. Pawlosky, A. Karthike-
   salingam, and V. Natarajan. Accelerating scientific discovery with Co-Scientist. Nature, 2026. doi:
   10.1038/s41586-026-10644-y.

K. Huang, Y. Jin, R. Li, M. Li, E. J. Candès, and J. Leskovec. Automated hypothesis validation with
  agentic sequential falsifications. arXiv preprint arXiv:2502.09858, 2025. URL https://doi.org/
  10.48550/arxiv.2502.09858.
D. Jurgens, S. Kumar, R. Hoover, D. McFarland, and D. Jurafsky. Measuring the evolution of a scientific
  field through citation frames. Transactions of the Association for Computational Linguistics, 6:
  391–406, 2018. doi: 10.1162/tacl_a_00028. URL https://aclanthology.org/Q18-1028/.

P. Li, F. Lin, S. Xing, X. Zheng, X. Hong, S. Yang, J. Sun, Z. Tu, and C. Ni. BibAgent: An agentic
   framework for traceable miscitation detection in scientific literature, 2026. URL https://arxiv.
   org/abs/2601.16993.
Y. Li, D. Choi, J. Chung, N. Kushman, J. Schrittwieser, R. Leblond, T. Eccles, J. Keeling, F. Gimeno,
   A. D. Lago, T. Hübert, P. Choy, C. de Masson d’Autume, I. Babuschkin, X. Chen, P.-S. Huang,
   J. Welbl, S. Gowal, A. Cherepanov, J. Molloy, D. J. Mankowitz, E. S. Robson, P. Kohli, N. de Freitas,
   K. Kavukcuoglu, and O. Vinyals. Competition-level code generation with AlphaCode. Science, 2022.
   doi: 10.1126/science.abq1158.

S. Nambanoor Kunnath, V. Stauber, R. Wu, D. Pride, V. Botev, and P. Knoth. ACT2: A multi-disciplinary
   semi-structured dataset for importance and purpose classification of citations. In N. Calzolari,
   F. Béchet, P. Blache, K. Choukri, C. Cieri, T. Declerck, S. Goggi, H. Isahara, B. Maegaard, J. Mariani,
   H. Mazo, J. Odijk, and S. Piperidis, editors, Proceedings of the Thirteenth Language Resources
   and Evaluation Conference, pages 3398–3406, Marseille, France, June 2022. European Language
   Resources Association. URL https://aclanthology.org/2022.lrec-1.363/.

A. Novikov, N. Vũ, M. Eisenberger, E. Dupont, P.-S. Huang, A. Z. Wagner, S. Shirobokov, B. M. Kozlovskii,
  F. J. R. Ruiz, A. Mehrabian, M. Kumar, A. See, S. Chaudhuri, G. Holland, A. Davies, S. Nowozin,
  P. Kohli, and M. Balog. AlphaEvolve: A coding agent for scientific and algorithmic discovery. arXiv
  preprint arXiv:2506.13131, 2025. URL https://doi.org/10.48550/arxiv.2506.13131.

O. Press, A. Hochlehnert, A. Prabhu, V. Udandarao, O. Press, and M. Bethge. CiteME: Can language
  models accurately cite scientific claims? In A. Globerson, L. Mackey, D. Belgrave, A. Fan, U. Paquet,
  J. Tomczak, and C. Zhang, editors, Advances in Neural Information Processing Systems, vol-
  ume 37, pages 7847–7877. Curran Associates, Inc., 2024. doi: 10.52202/079017-0252.
  URL                https://proceedings.neurips.cc/paper_files/paper/2024/file/
  0ef47f7b768e1a012e3d995ac8d8fac7-Paper-Datasets_and_Benchmarks_Track.pdf.
D. Pride and P. Knoth. An authoritative approach to citation classification. In Proceedings of the
  ACM/IEEE Joint Conference on Digital Libraries in 2020, JCDL ’20, pages 337–340, New York, NY,
  USA, 2020. Association for Computing Machinery. ISBN 9781450375856. doi: 10.1145/3383583.
  3398617.

D. Rao and C. Callison-Burch. BibTeX citation hallucinations in scientific publishing agents: Evaluation
  and mitigation, 2026. URL https://arxiv.org/abs/2604.03159.

                                                                                                           12

## Page 13

Checking Scientific Citations with Antigravity



B. Romera-Paredes, M. Barekatain, A. Novikov, M. Balog, M. Kumar, E. Dupont, F. J. R. Ruiz, J. S.
  Ellenberg, P. Wang, O. Fawzi, P. Kohli, and A. Fawzi. Mathematical discoveries from program search
  with large language models. Nature, 2023. doi: 10.1038/s41586-023-06924-6.

Y. Sakai, H. Kamigaito, and T. Watanabe. HalluCitation matters: Revealing the impact of hallucinated
   references with 300 hallucinated papers in ACL conferences. In Proceedings of the 64th Annual
   Meeting of the Association for Computational Linguistics (ACL), 2026. doi: 10.18653/v1/2026.
   acl-long.2189.

K. Shi, W. Sun, Z. Zhang, L. Sun, N. V. Chawla, and Y. Ye. CiteAudit: You cited it, but did you read it?
  A benchmark for verifying scientific references in the LLM era. arXiv preprint arXiv:2602.23452,
  2026. URL https://doi.org/10.48550/arxiv.2602.23452.

C. Si, D. Yang, and T. Hashimoto. Can LLMs generate novel research ideas? A large-scale human
  study with 100+ NLP researchers. arXiv preprint arXiv:2409.04109, 2024. URL https://doi.
  org/10.48550/arxiv.2409.04109.
M. Skarlinski, S. Cox, J. M. Laurent, J. D. Braza, M. M. Hinks, M. J. Hammerling, M. Ponnapati,
 S. G. Rodriques, and A. D. White. Language agents achieve superhuman synthesis of scientific
 knowledge. arXiv preprint arXiv:2409.13740, 2024. URL https://doi.org/10.48550/arxiv.
 2409.13740.
S. Teufel, A. Siddharthan, and D. Tidhar. Automatic classification of citation function. In D. Jurafsky
   and E. Gaussier, editors, Proceedings of the 2006 Conference on Empirical Methods in Natural Language
   Processing, pages 103–110, Sydney, Australia, July 2006. Association for Computational Linguistics.
   URL https://aclanthology.org/W06-1613/.

J. Thorne, A. Vlachos, C. Christodoulopoulos, and A. Mittal. FEVER: a large-scale dataset for fact
   extraction and VERification. In M. Walker, H. Ji, and A. Stent, editors, Proceedings of the 2018
   Conference of the North American Chapter of the Association for Computational Linguistics: Human
   Language Technologies, Volume 1 (Long Papers), pages 809–819, New Orleans, Louisiana, June
   2018. Association for Computational Linguistics. doi: 10.18653/v1/N18-1074. URL https:
   //aclanthology.org/N18-1074/.
M. Topaz, N. Roguin, P. Gupta, Z. Zhang, and L.-M. Peltonen. Fabricated citations: an au-
 dit across 2.5 million biomedical papers. The Lancet, 407(10541):1779–1781, 2026. doi:
 10.1016/S0140-6736(26)00603-3.

S. Tu, Y. Ma, J. Lin, Q. Zhang, X. Lan, J. Li, N. Xu, L. Li, and D. Zhao. PaperAudit-Bench: Benchmarking
   error detection in research papers for critical automated peer review. In Proceedings of the 2026
   Conference on Empirical Methods in Natural Language Processing (EMNLP), 2026. doi: 10.18653/
   2026.emnlp-main.474.

J. Vladika and F. Matthes. Scientific fact-checking: A survey of resources and approaches. In Findings of
   the Association for Computational Linguistics: ACL 2023, 2023. doi: 10.18653/v1/2023.findings-acl.
   387.

D. Wadden, S. Lin, K. Lo, L. L. Wang, M. van Zuylen, A. Cohan, and H. Hajishirzi. Fact or fiction:
  Verifying scientific claims. In B. Webber, T. Cohn, Y. He, and Y. Liu, editors, Proceedings of the 2020
  Conference on Empirical Methods in Natural Language Processing (EMNLP), pages 7534–7550, Online,
  Nov. 2020. Association for Computational Linguistics. doi: 10.18653/v1/2020.emnlp-main.609.
  URL https://aclanthology.org/2020.emnlp-main.609/.



                                                                                                      13

## Page 14

Checking Scientific Citations with Antigravity



W. H. Walters and E. I. Wilder. Fabrication and errors in the bibliographic citations generated by
 ChatGPT. Scientific Reports, 13(1):14045, 2023. doi: 10.1038/s41598-023-41032-5.

X. Yue, B. Wang, Z. Chen, K. Zhang, Y. Su, and H. Sun. Automatic evaluation of attribution by large
  language models. In Findings of the Association for Computational Linguistics: EMNLP 2023, 2023.
  doi: 10.18653/v1/2023.findings-emnlp.307.

Z. Zhao, Y. Wang, T. Stuart, M. D. Vaan, P. Ginsparg, and Y. Yin. LLM hallucinations in the wild: Large-
   scale evidence from non-existent citations, 2026. URL https://arxiv.org/abs/2605.07723.

M. Zhu, Y. Weng, L. Yang, and Y. Zhang. DeepReview: Improving LLM-based paper review with
 human-like deep thinking process. In Proceedings of the 63rd Annual Meeting of the Association for
 Computational Linguistics (ACL), 2025. doi: 10.18653/v1/2025.acl-long.1420.




                                                                                                     14
