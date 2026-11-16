---
article_id: b2c206cb6a3280c920d3
source_content_hash: e006646f9f84b12a1fb7625e79dcf5ba5b1f456a732c352407cd1256421d3aef
source_summary_hash: 542c49eb28867fc9bd981b90a9accc9ae7bb9a04aaf78bd4d45ac20c8a763bb8
generated_at: '2026-11-16T11:07:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Pythia's predictions on PHI-ML achieve a 30.1% character error rate
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:12+00:00'
  input_hash: 8df122e37ff034061683dae6f59b3e5e99d3045563f22682e75753209ea35d19
---

# Pythia: restoring missing characters in ancient Greek inscriptions with deep learning

The blog introduces Pythia, the first ancient text restoration model using deep neural networks to recover missing characters from damaged input, targeting Greek inscriptions from the 7th century BCE to the 5th century CE, operating at both character and word levels and providing ranked restoration hypotheses with confidence levels. On PHI-ML, converted from the largest digital corpus of Greek inscriptions (PHI), Pythia achieved a 30.1% character error rate versus 57.3% for evaluated human ancient historians (Oxford PhD students); the ground truth was among the Top-20 hypotheses in 73.5% of cases.

## Practical use

Offers epigraphers and other ancient-text researchers an assistive tool producing confidence-ranked restoration candidates; the code and PHI-ML pipeline are open-sourced and applicable to other ancient or modern languages.

## Evidence and limitations

Human baselines were Oxford PhD students, not senior epigraphers; outputs are hypotheses requiring scholarly review and cannot replace expert judgement.

[Source](https://deepmind.google/blog/restoring-ancient-text-using-deep-learning-a-case-study-on-greek-epigraphy)
