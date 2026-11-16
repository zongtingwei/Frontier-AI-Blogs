# Pythia: restoring missing characters in ancient Greek inscriptions with deep learning

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2019.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2019-10-15

The blog introduces Pythia, the first ancient text restoration model using deep neural networks to recover missing characters from damaged input, targeting Greek inscriptions from the 7th century BCE to the 5th century CE, operating at both character and word levels and providing ranked restoration hypotheses with confidence levels. On PHI-ML, converted from the largest digital corpus of Greek inscriptions (PHI), Pythia achieved a 30.1% character error rate versus 57.3% for evaluated human ancient historians (Oxford PhD students); the ground truth was among the Top-20 hypotheses in 73.5% of cases.

## Practical use

Offers epigraphers and other ancient-text researchers an assistive tool producing confidence-ranked restoration candidates; the code and PHI-ML pipeline are open-sourced and applicable to other ancient or modern languages.

## Evidence and limitations

Human baselines were Oxford PhD students, not senior epigraphers; outputs are hypotheses requiring scholarly review and cannot replace expert judgement.

[Source](https://deepmind.google/blog/restoring-ancient-text-using-deep-learning-a-case-study-on-greek-epigraphy)
