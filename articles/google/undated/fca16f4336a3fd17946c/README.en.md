# Predicting the Past with Ithaca: Restoring, Locating and Dating Ancient Greek Inscriptions (Greek Companion Report)

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/e95c63122c9e8ec402226c9adb02fe602da58a7cf57129db9fb92125869c15db.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

This report is the Greek-language companion to DeepMind's Nature publication on Ithaca, a neural network developed with Ca' Foscari University of Venice, Oxford, and the Athens University of Economics and Business. An extension of the 2019 Pythia model, Ithaca performs three tasks on ancient Greek inscriptions: restoring damaged text, attributing geographic origin, and estimating date. Trained on the Packard Humanities Institute's digital archive of ancient Greek inscriptions using both words and individual characters as input, it achieved 62% accuracy in text restoration, 71% in geographic attribution, and dating within 30 years of historians' given ranges. Human-AI collaboration is emphasized: historians alone restored inscriptions at 25% accuracy, rising to 72% with Ithaca. In the contested Athenian decrees case, after retraining with the disputed inscriptions removed, Ithaca's mean predicted date was 421 BCE, close to the more recent estimate of 420 BCE; on a PHI re-evaluation, PHI's dates averaged 27 years off versus only 5 years for Ithaca. The model outputs multiple restoration hypotheses, a probability distribution over 84 regions, decade-level dating from 800 BCE to 800 CE, and saliency map interpretability, with an interactive website plus open-source code, models, and Colaboratory notebooks.

## Practical use

Helps historians, educators, and museums understand Ithaca's methods and performance metrics. The multi-hypothesis outputs and geographic and date probability designs serve as a reference model for AI-assisted tools in the humanities, and the open-source code and trained models enable reproduction or extension to other ancient writing systems.

## Evidence and limitations

Performance figures come from DeepMind's self-reported experimental evaluations. Restorations and dates are probabilistic predictions requiring historians' verification and cannot replace expert judgment; training relies on PHI's date labels, with risk of labeling bias, and the Athenian decrees case is a single example offering reference value rather than a verdict on the scholarly debate.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/restoring-and-attributing-ancient-texts-using-deep-neural-networks/Ancient_Texts_(Greek).pdf)
