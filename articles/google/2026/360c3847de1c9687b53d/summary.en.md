---
article_id: 360c3847de1c9687b53d
source_content_hash: ad62439d25a64b92ded35135961d53f640954c2184742ea88a009e7a86e805b8
source_summary_hash: 5352b11915d99b904c70bba4765e26b24099443102393cbb489163265c6907fa
generated_at: '2026-12-02T01:48:18+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: 'more tasks succeed and the number

  of tokens and model calls necessary to complete tasks is reduced'
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-02T01:49:04+00:00'
  input_hash: a6cfd3fe532fbbb200de2ec2aeb4e7021bdc2c128de14b122084a90f2c85ff99
---

# Google DeepMind Science Skills for Antigravity: Towards Efficient and Reliable Scientific Workflows

Google DeepMind's Science team built a set of quality-tested Science Skills for the Antigravity agent platform, using the cross-vendor Agent Skills standard with instruction files, scripts, and APIs covering about 40 resources. The skills span four categories: genomics/transcriptomics/regulatory biology (11, e.g., AlphaGenome, ClinVar, gnomAD, GTEx, JASPAR), proteomics and structural biology (10, e.g., AlphaFold Database, InterPro, PDB, UniProt), cheminformatics and clinical translation (5, e.g., ChEMBL, PubChem, OpenTargets), and literature/pathway/ontology (8, e.g., PubMed, Reactome), plus a workflow-skill-creator that generates custom skills from human demonstrations. Quality testing included unit tests, multi-skill workflow tests, and 67 internal capability tests independent of specific skills (scored by an LLM autorater); on those 67 tests, reliability with skills rose from 49% to 93% for Gemini 3 Flash and from 67% to 91% for Gemini 3.1 Pro, while average token consumption dropped roughly 2x (Flash: 13,952 to 6,827; Pro: 5,828 to 3,588). On the external BioReason benchmark only the VEP subsets were evaluated (due to KEGG licensing), where Flash with skills improved VEP-Coding from 41.4% to 60.9% and VEP-Non-SNV from 46.6% to 81.6%; the report notes limitations including that the Agent Skills standard lacks a reproducible execution environment (mitigated with the uv package manager), limited coverage, and no long-duration multi-step workflows in evaluation.

## Practical use

Useful for understanding how structured skills (instructions + scripts + data resources) improve scientific agent reliability and token efficiency. All skills use public APIs and are open-sourced on GitHub (google-deepmind/science-skills); researchers can reuse its layered testing approach (unit/workflow/capability tests) to build and validate their own agent skill packs, or directly use its biological database access and workflow automation skills.

## Evidence and limitations

All reliability, token-efficiency, and BioReason figures are self-reported by the team; the 67 internal tests were scored by an LLM autorater on a limited, self-selected task set. BioReason evaluation covered only two VEP subsets with Gemini 3 Flash only; capability tests use binary scoring and don't cover long-horizon multi-step workflows; skills depend on external database API availability and terms of service, execution environment standardization adds constraints, and results reflect only the report's status at publication (2026-05).

[Source](https://storage.googleapis.com/deepmind-media/papers/google_deepmind_science_skills_for_antigravity_towards_efficient_and_reliable_scientific_workflows.pdf)
