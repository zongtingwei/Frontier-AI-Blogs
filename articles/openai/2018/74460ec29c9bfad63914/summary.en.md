---
article_id: 74460ec29c9bfad63914
source_content_hash: 755cf35ed230105ca88179203351a5195092dcbdda2f90e37b11efafe959629d
source_summary_hash: 5dabf95d26d5868d85142b879d0e02df33d33e0425025d9397dec1c01ee9a92c
generated_at: '2026-11-13T10:54:56+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We also evaluated our approach on humans by giving them examples generated
  by the teacher network.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:13+00:00'
  input_hash: 08b637c2c51b6e989ffd9f89ce81d5f776f082aae38a3da4966d69730fc124f0
---

# Interpretable Machine Learning Through Teaching

The article proposes a two-stage teaching method: a student network is first trained with randomly sampled examples, then a teacher network is trained to select a small set of examples that best communicate the target concept, keeping machine-to-machine communication aligned with human-understandable concepts. The study covers Boolean, hierarchical, probabilistic, and rule-based concepts, with teachers typically varying irrelevant attributes while keeping shared ones. The authors report that human subjects judged concepts more accurately using teacher-selected examples than random ones.

## Practical use

Provides a method reference for teaching example selection and interpretable agent communication, particularly explaining why staged training helps avoid arbitrary encodings that neither side can understand.

## Evidence and limitations

The study only examined teaching via examples. The article does not give human experiment sample sizes or specific improvement magnitudes, and does not validate broader communication forms.

[Source](https://openai.com/index/interpretable-machine-learning-through-teaching)
