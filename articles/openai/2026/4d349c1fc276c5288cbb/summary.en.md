---
article_id: 4d349c1fc276c5288cbb
source_content_hash: 10471dcf560b2448582fac2e306a4f4e3555406f601fa10ce8a57eae6346ccf1
source_summary_hash: fa2f25b5e42b75fa96e2f63545c27098d586e867ed46a83f226bfba9cf1ee5d2
generated_at: '2026-11-21T03:37:03+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a retrospective multimodal benchmark comprising 99 medicinal chemistry
  problems based on
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-21T03:37:49+00:00'
  input_hash: b8a3b07c61ec43f48d7eab39ae7fbb0a4393c76eda286ae5b37e77450b2fd211
---

# MedChemBench: Evaluating complex multimodal reasoning in medicinal chemistry

This technical report introduces MedChemBench (MCB), a retrospective multimodal benchmark built from recent papers and patents, containing 99 medicinal chemistry tasks sourced from 117 publications and covering 761 independently scored molecular structures. Tasks fall into seven categories: integrated lead selection (48), SAR prediction (26), ADME and delivery (8), safety and risk (4), molecular design and enumeration (6), experimental biology and mechanism (3), and retrosynthesis (4), with 85/99 tasks spanning multiple scientific domains. Scoring combines deterministic checks (e.g., exact match of RDKit-canonicalized SMILES) with GPT-6 Astra rubric grading of scientific reasoning; the four scoring components average 37.49% for molecular structure, 35.78% for scientific argumentation, 17.51% for ranking and candidate selection, and 8.92% for numeric/categorical prediction. The report evaluates eleven GPT models in 61 model-effort combinations over 60,390 responses: the highest average score is 83.83% (GPT-6 Astra at max effort), and under the xhigh setting shared by all models, scores range from 35.02% (GPT-6 Luna) to 83.33% (GPT-6 Astra). The largest model gap is in molecular structure reconstruction: at xhigh, GPT-6 Astra scores 95.37% versus 47.31% for GPT-5.6 Sol, with some models showing serious connectivity and stereochemistry errors. Adding source DOIs changed average scores by only -0.23 to +0.80 percentage points, but training-data memorization cannot be ruled out.

## Practical use

Useful for understanding the practical capability limits and failure patterns of frontier large models on real medicinal chemistry decision tasks (lead selection, SAR prediction, ADME prediction, retrosynthesis, etc.); its scoring design (exact molecular graph matching, multiplicative-error numeric scoring, Jaccard set scoring, and model-judge rubrics) serves as a methodological reference for building similar science benchmarks; the report also relates test-time compute increases to scores and describes contamination checks.

## Evidence and limitations

The benchmark is a retrospective, single-turn evaluation whose numeric predictions mainly measure agreement with single historical cases, not prospective experimental success; the median source publication year is 2025, so memorization risk is not fully excluded by the DOI test. Open-ended design and synthesis questions are partly tied to reference answers, possibly underestimating viable alternatives; GPT-6 Astra's 83.83% suggests the benchmark is nearing saturation; clinical development is out of scope, and results are model evaluations only, not validation of real-world drug development effectiveness.

[Source](https://cdn.openai.com/pdf/09c4ec60-a32e-4652-837b-1811368a3bb0/medchembench-paper.pdf)
