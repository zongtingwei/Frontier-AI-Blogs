# Towards Expert-Level Medical Question Answering with Large Language Models (Med-PaLM 2 Technical Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/ce09699bf43beaf8b4ff85299396e79bcb76f0fa6c1c120a1d2706013e73f326.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-05-16

Google Research and DeepMind's Med-PaLM 2 is built on PaLM 2, instruction-tuned on the MultiMedQA training sets (MedQA, MedMCQA, HealthSearchQA, LiveQA, MedicationQA), and introduces an ensemble refinement (ER) prompting strategy: the model generates multiple reasoning paths per question, then conditions on them to produce refined answers with multi-round majority voting. On MedQA (USMLE-style), the unified model with ER reached 85.4% and a MedQA-only fine-tuned version up to 86.5%, a gain of more than 19 points over Med-PaLM (67.2%), with reported MedMCQA 72.3%, PubMedQA 81.8% (self-consistency), and MMLU clinical topics at or near state of the art, compared against GPT-4 and GPT-4-base. In long-form evaluation on 1066 consumer medical questions, physicians rated Med-PaLM 2's answers better than physician answers on eight of nine clinically relevant dimensions (p < 0.001), e.g., medical consensus agreement 72.9% vs 11.8%; on two new adversarial sets (58 general, 182 health equity questions) it significantly outperformed Med-PaLM on all dimensions, e.g., likelihood of low harm 90.6% vs 79.4%. The report also analyzed train-test overlap (0.9%–48.0%), finding slightly higher scores on overlapping questions but mostly non-significant differences.

## Practical use

Useful for understanding domain fine-tuning and prompting strategies for medical LLMs (especially ER's two-stage design and sampling cost), the MultiMedQA and adversarial long-form evaluation framework, and a conservative overlap analysis for test contamination; the multi-dimensional physician rubric and pairwise ranking workflow offer a reference for medical model evaluation design.

## Evidence and limitations

The report states its evaluation rubric was not formally validated, physicians answered without a specified clinical scenario and only once per question, so results may not generalize to all medical QA settings; Med-PaLM 2's longer answers may bias preference ratings. Adversarial evaluation was limited in scope and cannot be read as a full assessment of safety, bias, and equity; harm likelihood and consensus agreement are human-judged results, and the report notes real-world validation of effectiveness and safety is still needed.

[Source](https://arxiv.org/pdf/2305.09617)
