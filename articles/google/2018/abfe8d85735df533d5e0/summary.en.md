---
article_id: abfe8d85735df533d5e0
source_content_hash: 267e11cb8fbbb176b781ae05563b5d5c50a2627cba6e05a548fa3237c64417ec
source_summary_hash: 4388829a28d01b315b89b9336f8f41e5223099130c8532b3a49a695dc680a8cc
generated_at: '2026-11-16T15:50:45+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The proposed system achieves a word error rate (WER) of 40.9% as measured
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:47+00:00'
  input_hash: 3cc9372e972267d98cbbdc0818a6c1ed444eb88cd149070bd5339b1af2884967
---

# Large-Scale Visual Speech Recognition

A technical report from DeepMind and Google describes a scalable open-vocabulary visual speech recognition (lipreading) system. The authors built LSVSR, then the largest lipreading dataset, extracting 3,886 hours of paired face-video and phoneme-sequence data from filtered YouTube videos with a 127,055-word vocabulary. The pipeline includes data filtering (length/language/quality, FaceNet face detection and tracking, landmark smoothing, view normalization, V2P-Sync audio-visual sync filtering) and a V2P neural network: five 3D convolutional layers for spatiotemporal features, three bidirectional LSTMs (hidden size 768) trained with CTC loss to predict phoneme distributions, decoded to words via an FST cascade (CTC post-processing, lexicon, 5-gram language model). On a held-out test set of about 37 minutes, V2P achieved 40.9% word error rate (WER), beating professional lipreaders (86.4% with context, 92.9% without), reproduced LipNet variants (89.8%), and WAS variants (76.8%); a V2P not trained on LRS3-TED still achieved 47.0% WER (filtered) and 55.1% (full set) on that dataset. The phoneme-plus-CTC design also allows swapping vocabularies and language models without retraining.

## Practical use

Demonstrates a systematic approach to large-vocabulary continuous lipreading: large-scale data pipeline design, phoneme-level CTC modeling to avoid homophene ambiguity, and FST decoding decoupled from the language model—useful for understanding lipreading system construction, data filtering strategies, and empirical comparisons of phoneme versus character modeling paradigms.

## Evidence and limitations

The model performs well only under controlled conditions: frontal views (head yaw/pitch within ±30°), specific distances, and high-quality video, with degraded performance otherwise. WERs were measured on the authors' own test sets, the professional lipreader tests covered only 153–274 clips with extra context, the dataset and model date from that era with no clinical application validation, and the appendix discussion of medical uses is a forward-looking expert description.

[Source](https://arxiv.org/pdf/1807.05162)
