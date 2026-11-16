---
article_id: 0e2563a2d6c6d9592839
source_content_hash: f30ea63173e599dbf4c933df0ec7f96b950700cda387552560d5c106e3bd0441
source_summary_hash: 9b432baf9953f72fe51f054d4b67d7c6b32fca0e2c6b9fa0be7d5610d8021626
generated_at: '2026-11-16T11:12:38+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Our evaluations show that Ithaca achieves 62% accuracy in restoring
  damaged
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:38+00:00'
  input_hash: d6bbd07a8f76bccc1b0caab86197ec117cd81e365dea26306ee6e161946e2b96
---

# Ithaca: Collaboratively Restoring, Localizing, and Dating Ancient Greek Inscriptions

DeepMind and university partners in Venice, Oxford, and Athens introduce Ithaca in a Nature paper as a system for restoring damaged inscriptions, inferring their places of origin, and assisting with dating. Official evaluation reports 62% restoration accuracy, 71% geographical-attribution accuracy, and dates within 30 years of ground-truth ranges. The model uses both words and characters with sparse self-attention and provides restoration hypotheses, probabilities across 84 regions, chronological distributions, and saliency maps. Historians in the experiment achieved 25% restoration accuracy alone and 72% with Ithaca; in a retrained held-out test of disputed decrees, its average prediction was 421 BCE, close to newer historical reassessments.

## Practical use

Provides an interpretable human–AI workflow for epigraphy. The post also introduces a free interactive version, open-source code, a pretrained model, and a Colaboratory notebook available at the time for researchers, educators, museum staff, and further research.

## Evidence and limitations

The metrics come from specific ancient Greek inscription datasets and experiments. Predictions still require historians’ judgment and are neither universally applicable nor definitive dates. The decree test depends on held-out retraining and newly proposed reference dates, while versions for other ancient languages were still under development.

[Source](https://deepmind.google/blog/predicting-the-past-with-ithaca)
