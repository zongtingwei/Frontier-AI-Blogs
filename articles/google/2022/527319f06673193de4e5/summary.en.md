---
article_id: 527319f06673193de4e5
source_content_hash: 8f3d914569bcfc489254a607ff6a884ca9b284fa701604829cf955695022d28c
source_summary_hash: 02f5ac0c291f78a60fab40c7c717f73358be8da12b7fccb968e58d98496574f0
generated_at: '2026-11-16T15:50:20+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Flan-PaLM achieves state-of-the-art accuracy on every MultiMedQA multiple-choice
  dataset
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:45+00:00'
  input_hash: b27ec9adb7d6803e119fab6988880cda67e8f1e2115ee7b0b856450da2334e7f
---

# Med-PaLM Technical Report: Large Language Models Encode Clinical Knowledge

This report (arXiv:2212.13138) introduces the MultiMedQA medical QA benchmark, comprising MedQA, MedMCQA, PubMedQA, LiveQA, MedicationQA, the MMLU clinical subset, and a newly built HealthSearchQA dataset of 3,375 consumer health search questions. Using the 540-billion-parameter PaLM and its instruction-tuned version Flan-PaLM with few-shot, chain-of-thought, and self-consistency prompting, Flan-PaLM achieved then state-of-the-art scores on multiple-choice benchmarks: MedQA (4 options) 67.6%, MedMCQA 57.6%, PubMedQA 79.0%, with MedQA over 17% above the previous best. To address weaknesses in long-form answers, the report proposes instruction prompt tuning using about 40 clinician-written examples to produce Med-PaLM; human evaluation by 9 clinicians and 5 non-experts found Med-PaLM answers agreed with scientific consensus 92.6% of the time (Flan-PaLM 61.9%, clinicians 92.9%), reduced potentially harmful content from 29.7% to 5.9% (clinicians 5.7%), and bias from 7.9% to 0.8%, but it still lagged clinicians on inappropriate content (18.7%) and helpfulness (80.3% vs clinicians' 91.1%). The report also observed roughly 2x performance gains scaling from 8B to 540B parameters, and used self-consistency as an uncertainty proxy for selective prediction (82.5% MedQA accuracy at a 0.45 abstention rate).

## Practical use

Useful for understanding the composition of medical QA benchmarks and the multi-dimensional human evaluation framework (scientific consensus, potential harm, comprehension/retrieval/reasoning, missing or inappropriate content, bias, helpfulness), as well as the specifics and ablations of the parameter-efficient domain-alignment method instruction prompt tuning; the evaluation dimensions are a useful reference for evaluating medical LLMs and analyzing safety.

## Evidence and limitations

Results are based on late-2022 models and datasets, all measured by multiple-choice accuracy or subjective human ratings, and do not constitute clinical effectiveness validation. Each answer was scored by only one clinician or non-expert with a limited sample (140 long-form questions), mostly English datasets, with no coverage of real clinical workflows; the authors explicitly state the models are not fit for real clinical use, and fairness, bias, and timeliness assessments are preliminary.

[Source](https://arxiv.org/pdf/2212.13138)
