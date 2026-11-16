# Aeneas: The First AI Model for Contextualizing Ancient Inscriptions

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-07-23

The blog introduces Aeneas, a multimodal generative model published in Nature and co-developed with the University of Nottingham for contextualizing Latin inscriptions. Built on the Latin Epigraphic Dataset (LED) of over 176,000 inscriptions curated from EDR, EDH, and EDCS-ELT, it takes text and images as input to retrieve parallels, restore gaps of unknown length, and predict dating and attribution among 62 Roman provinces. It achieves 73% Top-20 restoration accuracy for gaps up to ten characters (58% when length is unknown), 72% provincial attribution accuracy, and dating within 13 years of historians' ranges.

## Practical use

Researchers can use Aeneas interactively at predictingthepast.com or via the open-sourced code and LED dataset; a collaborative study with 23 historians showed that combining its parallels and predictions improved restoration, attribution, and dating performance.

## Evidence and limitations

The model was trained on Latin inscriptions and needs adaptation for other ancient languages; its dating of the Res Gestae Divi Augusti is a probabilistic distribution, quantitatively representing existing scholarly hypotheses rather than a definitive conclusion.

[Source](https://deepmind.google/blog/aeneas-transforms-how-historians-connect-the-past)
