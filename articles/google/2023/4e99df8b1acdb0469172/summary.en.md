---
article_id: 4e99df8b1acdb0469172
source_content_hash: 64849881a838a3a329c7aeca8c687f0682f7da01a100374564b3ccd0a884e620
source_summary_hash: 133391949961c88bdcaf233bb0c5387c25822ae5114c21e9181bbaf808fbfba0
generated_at: '2026-11-16T15:50:19+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Med-PaLM 2 scored up to 86.5% on the MedQA dataset, improving upon
  Med-PaLM by over 19%
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: b1cb4055906fe53780886901c687555d594ef2ccf953ae4cf28eb02adc5e7c2d
---

# Towards Expert-Level Medical Question Answering with Large Language Models (Med-PaLM 2 Technical Report)

Google Research and DeepMind's Med-PaLM 2 is built on PaLM 2, instruction-tuned on the MultiMedQA training sets (MedQA, MedMCQA, HealthSearchQA, LiveQA, MedicationQA), and introduces an ensemble refinement (ER) prompting strategy: the model generates multiple reasoning paths per question, then conditions on them to produce refined answers with multi-round majority voting. On MedQA (USMLE-style), the unified model with ER reached 85.4% and a MedQA-only fine-tuned version up to 86.5%, a gain of more than 19 points over Med-PaLM (67.2%), with reported MedMCQA 72.3%, PubMedQA 81.8% (self-consistency), and MMLU clinical topics at or near state of the art, compared against GPT-4 and GPT-4-base. In long-form evaluation on 1066 consumer medical questions, physicians rated Med-PaLM 2's answers better than physician answers on eight of nine clinically relevant dimensions (p < 0.001), e.g., medical consensus agreement 72.9% vs 11.8%; on two new adversarial sets (58 general, 182 health equity questions) it significantly outperformed Med-PaLM on all dimensions, e.g., likelihood of low harm 90.6% vs 79.4%. The report also analyzed train-test overlap (0.9%–48.0%), finding slightly higher scores on overlapping questions but mostly non-significant differences.

## Practical use

Useful for understanding domain fine-tuning and prompting strategies for medical LLMs (especially ER's two-stage design and sampling cost), the MultiMedQA and adversarial long-form evaluation framework, and a conservative overlap analysis for test contamination; the multi-dimensional physician rubric and pairwise ranking workflow offer a reference for medical model evaluation design.

## Evidence and limitations

The report states its evaluation rubric was not formally validated, physicians answered without a specified clinical scenario and only once per question, so results may not generalize to all medical QA settings; Med-PaLM 2's longer answers may bias preference ratings. Adversarial evaluation was limited in scope and cannot be read as a full assessment of safety, bias, and equity; harm likelihood and consensus agreement are human-judged results, and the report notes real-world validation of effectiveness and safety is still needed.

[Source](https://arxiv.org/pdf/2305.09617)
