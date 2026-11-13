---
article_id: a4a912d18824ad27e2b1
source_content_hash: a5c82e12fbe44168ff2528098fea4547c6e497daf5c60c34a41304138fc64a7e
source_summary_hash: dd04259fe174e86572e96720ef866bc06aed3417c8180e0e412b482ee9fab635
generated_at: '2026-11-13T10:53:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: When given a question, the model generates both an answer and a level
  of confidence
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:54:57+00:00'
  input_hash: f3b4d0434acc0adb9dadda3865ab08106af3e46873d17b8c3f711e2ca4a8e118
---

# Teaching models to express their uncertainty in words

The research reports that GPT-3 can generate answers together with natural-language confidence levels without reading the model's logits, with those confidences corresponding to reasonably well-calibrated probabilities. The authors propose the CalibratedMath task suite, compare language-expressed versus logit-derived uncertainty, find both retain some calibration under distribution shift, and present evidence that this generalization relates to latent representations linking answers to epistemic uncertainty in pretraining.

## Practical use

A research reference for designing QA systems that express confidence and for evaluating them, focused on checking whether stated confidence matches actual correctness rates.

## Evidence and limitations

The abstract claims only moderate calibration under distribution shift and cannot guarantee reliability on arbitrary tasks; the role of latent representations is an evidence-supported interpretation, not a full causal validation.

[Source](https://openai.com/index/teaching-models-to-express-their-uncertainty-in-words)
