---
article_id: 4f1e76d04dfc68cdcb7b
source_content_hash: 5dd7ab64839bdd2460819d814887fd50f2cd3c0364bc56c9f520e0f681657cba
source_summary_hash: 78f624fbc5eed55c993faacb171535d9fe8defe48754ccbfc0796f674c618e5a
generated_at: '2026-12-15T06:22:34+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: "a benchmark of\n        100 tasks spanning map reconstruction, atomic\
  \ model building, and local resolution\n        improvement across diverse complexes"
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T06:23:22+00:00'
  input_hash: 300ce366a278ccaf2d7735ef78fa86b1d346f7cfa4b681d7f8ef8af016b93111
---

# CryoAnalysisBench Technical Report: GPT-6.2 Astra Autonomously Completes Cryo-EM Data Analysis Benchmark

Released December 10, 2026 by Ligo Biosciences and OpenAI, CryoAnalysisBench is a benchmark of 100 tasks spanning density map reconstruction, atomic model building, and local resolution improvement, with samples covering various symmetries, masses from 40 kDa to 8 MDa, and deposited resolutions of 1.54–10.5 Å. Agents run in isolated containers with no network or specialized software by default, and outputs are scored against expert-deposited maps or models. GPT-6.2 Astra approaches or reaches expert level on high-symmetry or large-mass samples: 20S proteasome reconstruction reached 2.03 Å (expert 2.10 Å, in 3.5 hours), with resolutions within 0.1 Å of experts for apoferritin, beta-galactosidase, and 70S ribosome; without RELION, twice as many structures exceeded a 0.8 reward in roughly half the time. Atomic model building took a median 2.5 hours, with Astra averaging 0.76 reward and 72% of C-alpha atoms within 0.5 Å of expert models, rising to 0.90 with Coot (mainly improved geometry). Weaknesses were pronounced at low symmetry (C1 median reward 0.37) and low mass (no successes below 100 kDa, all rewards under 0.5); on over 60% of tasks Astra's submissions bore little resemblance to deposited maps, often retaining junk particle classes; a TRPV2 case showed it rejecting a better initial model and never recovering; without Coot, 27/30 tasks had more clashes, rotamer, and Ramachandran outliers than experts; and a KSR–MEK case revealed failure to consider hydrogen atom placement. The report notes complexes with significant heterogeneity were not tested.

## Practical use

Useful for understanding AI agents' real capabilities and failure modes in end-to-end cryo-EM data analysis: the report provides per-task reward breakdowns, resolution comparisons, time and cost figures (e.g., apoferritin API cost $40.34), and four detailed trajectory analyses (20S proteasome, TRPV2, huntingtin–HAP40, KSR–MEK), showing how the agent mimics expert workflows, writes its own code, and self-trains a CNN, plus typical judgment errors like junk-class retention and incorrect model comparison.

## Evidence and limitations

Results rest on a vendor-selected set of 100 benchmark tasks and expert-deposited references, mostly reconstruction tasks in the 2–4 Å range; samples with large conformational heterogeneity were not tested. Evaluation is computational scoring, not wet-lab or clinical validation, and the report is self-reported by the vendor and partners, so performance reflects only benchmark tasks and does not guarantee applicability to other datasets.

[Source](https://cdn.openai.com/pdf/cryoanalysisbench.pdf)
