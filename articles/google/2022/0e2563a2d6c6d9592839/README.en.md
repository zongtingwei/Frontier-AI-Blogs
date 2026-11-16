# Ithaca: Collaboratively Restoring, Localizing, and Dating Ancient Greek Inscriptions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-03-09

DeepMind and university partners in Venice, Oxford, and Athens introduce Ithaca in a Nature paper as a system for restoring damaged inscriptions, inferring their places of origin, and assisting with dating. Official evaluation reports 62% restoration accuracy, 71% geographical-attribution accuracy, and dates within 30 years of ground-truth ranges. The model uses both words and characters with sparse self-attention and provides restoration hypotheses, probabilities across 84 regions, chronological distributions, and saliency maps. Historians in the experiment achieved 25% restoration accuracy alone and 72% with Ithaca; in a retrained held-out test of disputed decrees, its average prediction was 421 BCE, close to newer historical reassessments.

## Practical use

Provides an interpretable human–AI workflow for epigraphy. The post also introduces a free interactive version, open-source code, a pretrained model, and a Colaboratory notebook available at the time for researchers, educators, museum staff, and further research.

## Evidence and limitations

The metrics come from specific ancient Greek inscription datasets and experiments. Predictions still require historians’ judgment and are neither universally applicable nor definitive dates. The decree test depends on held-out retraining and newly proposed reference dates, while versions for other ancient languages were still under development.

[Source](https://deepmind.google/blog/predicting-the-past-with-ithaca)
