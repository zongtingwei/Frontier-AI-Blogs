# Large-Scale Visual Speech Recognition

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/0ce7f6be81accf122e1c5c717c32427f27a91feaf7aa20aee0a3aac7691ffa67.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2018-10-01

A technical report from DeepMind and Google describes a scalable open-vocabulary visual speech recognition (lipreading) system. The authors built LSVSR, then the largest lipreading dataset, extracting 3,886 hours of paired face-video and phoneme-sequence data from filtered YouTube videos with a 127,055-word vocabulary. The pipeline includes data filtering (length/language/quality, FaceNet face detection and tracking, landmark smoothing, view normalization, V2P-Sync audio-visual sync filtering) and a V2P neural network: five 3D convolutional layers for spatiotemporal features, three bidirectional LSTMs (hidden size 768) trained with CTC loss to predict phoneme distributions, decoded to words via an FST cascade (CTC post-processing, lexicon, 5-gram language model). On a held-out test set of about 37 minutes, V2P achieved 40.9% word error rate (WER), beating professional lipreaders (86.4% with context, 92.9% without), reproduced LipNet variants (89.8%), and WAS variants (76.8%); a V2P not trained on LRS3-TED still achieved 47.0% WER (filtered) and 55.1% (full set) on that dataset. The phoneme-plus-CTC design also allows swapping vocabularies and language models without retraining.

## Practical use

Demonstrates a systematic approach to large-vocabulary continuous lipreading: large-scale data pipeline design, phoneme-level CTC modeling to avoid homophene ambiguity, and FST decoding decoupled from the language model—useful for understanding lipreading system construction, data filtering strategies, and empirical comparisons of phoneme versus character modeling paradigms.

## Evidence and limitations

The model performs well only under controlled conditions: frontal views (head yaw/pitch within ±30°), specific distances, and high-quality video, with degraded performance otherwise. WERs were measured on the authors' own test sets, the professional lipreader tests covered only 153–274 clips with extra context, the dataset and model date from that era with no clinical application validation, and the appendix discussion of medical uses is a forward-looking expert description.

[Source](https://arxiv.org/pdf/1807.05162)
