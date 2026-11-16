# MUVE Uses Visual Grounding in Video for Unsupervised Word Translation

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2020.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2020-03-11

MUVE trains on disjoint, unpaired sets of topically similar videos narrated in different languages. Alternating between languages while sharing the video representation allows it to align words and narrations in a joint bilingual-visual embedding space. The blog reports that MUVE can complement language-only methods trained on unpaired corpora and improve unsupervised word translation, especially for highly different languages such as English–Korean or English–Japanese, corpora with differing statistics, or limited training data.

## Practical use

It suggests a way to use visual supervision for unsupervised bilingual word embeddings and word translation when parallel text is unavailable but comparable narrated videos exist.

## Evidence and limitations

No numerical results are provided, and the findings concern word translation under the stated conditions rather than general sentence translation. The approach depends on cross-language videos sharing comparable topics and visual situations.

[Source](https://deepmind.google/blog/visual-grounding-in-video-for-unsupervised-word-translation)
