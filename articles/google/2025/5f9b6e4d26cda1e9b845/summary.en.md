---
article_id: 5f9b6e4d26cda1e9b845
source_content_hash: 183d551e96ee5b57117d972dfd69aa4f679ace952d80370436fca572836783a9
source_summary_hash: 827ece6c436382c2bed153b367c451c1a77dacd0aebe88581fa60cf812ba55a8
generated_at: '2026-11-16T11:07:22+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: comprising over 176,000 Latin inscriptions from across the ancient
  Roman world
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:22+00:00'
  input_hash: a99d1f09e617857de6fd1ef557f38ea70dd397fc6c1b07ec7ca43c0e428ed065
---

# Aeneas: The First AI Model for Contextualizing Ancient Inscriptions

The blog introduces Aeneas, a multimodal generative model published in Nature and co-developed with the University of Nottingham for contextualizing Latin inscriptions. Built on the Latin Epigraphic Dataset (LED) of over 176,000 inscriptions curated from EDR, EDH, and EDCS-ELT, it takes text and images as input to retrieve parallels, restore gaps of unknown length, and predict dating and attribution among 62 Roman provinces. It achieves 73% Top-20 restoration accuracy for gaps up to ten characters (58% when length is unknown), 72% provincial attribution accuracy, and dating within 13 years of historians' ranges.

## Practical use

Researchers can use Aeneas interactively at predictingthepast.com or via the open-sourced code and LED dataset; a collaborative study with 23 historians showed that combining its parallels and predictions improved restoration, attribution, and dating performance.

## Evidence and limitations

The model was trained on Latin inscriptions and needs adaptation for other ancient languages; its dating of the Res Gestae Divi Augusti is a probabilistic distribution, quantitatively representing existing scholarly hypotheses rather than a definitive conclusion.

[Source](https://deepmind.google/blog/aeneas-transforms-how-historians-connect-the-past)
