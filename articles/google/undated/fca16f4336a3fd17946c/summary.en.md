---
article_id: fca16f4336a3fd17946c
source_content_hash: d503cf3c40852b75b57b1285c0a3e831cd94dfe0c2cbfb04a330deeb7c5c710e
source_summary_hash: 9e33267091e2cee5a6c402a7c58cf4a754acf4343dbbc4f5d60ffd248f5df41f
generated_at: '2026-11-16T15:51:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Ιθάκη επιτυγχάνει ακρίβεια 62% στην αποκατάσταση κατεστραμμένων κειμένων,
  71% ακρίβεια στην αναγνώριση της αρχικής τους θέσης
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:41+00:00'
  input_hash: dad7a89c9b52e65d2a8c61f2f01c81d9e9aba9e57405e027239af2dea76acf01
---

# Predicting the Past with Ithaca: Restoring, Locating and Dating Ancient Greek Inscriptions (Greek Companion Report)

This report is the Greek-language companion to DeepMind's Nature publication on Ithaca, a neural network developed with Ca' Foscari University of Venice, Oxford, and the Athens University of Economics and Business. An extension of the 2019 Pythia model, Ithaca performs three tasks on ancient Greek inscriptions: restoring damaged text, attributing geographic origin, and estimating date. Trained on the Packard Humanities Institute's digital archive of ancient Greek inscriptions using both words and individual characters as input, it achieved 62% accuracy in text restoration, 71% in geographic attribution, and dating within 30 years of historians' given ranges. Human-AI collaboration is emphasized: historians alone restored inscriptions at 25% accuracy, rising to 72% with Ithaca. In the contested Athenian decrees case, after retraining with the disputed inscriptions removed, Ithaca's mean predicted date was 421 BCE, close to the more recent estimate of 420 BCE; on a PHI re-evaluation, PHI's dates averaged 27 years off versus only 5 years for Ithaca. The model outputs multiple restoration hypotheses, a probability distribution over 84 regions, decade-level dating from 800 BCE to 800 CE, and saliency map interpretability, with an interactive website plus open-source code, models, and Colaboratory notebooks.

## Practical use

Helps historians, educators, and museums understand Ithaca's methods and performance metrics. The multi-hypothesis outputs and geographic and date probability designs serve as a reference model for AI-assisted tools in the humanities, and the open-source code and trained models enable reproduction or extension to other ancient writing systems.

## Evidence and limitations

Performance figures come from DeepMind's self-reported experimental evaluations. Restorations and dates are probabilistic predictions requiring historians' verification and cannot replace expert judgment; training relies on PHI's date labels, with risk of labeling bias, and the Athenian decrees case is a single example offering reference value rather than a verdict on the scholarly debate.

[Source](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/restoring-and-attributing-ancient-texts-using-deep-neural-networks/Ancient_Texts_(Greek).pdf)
