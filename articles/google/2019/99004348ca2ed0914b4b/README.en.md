# Sample Efficient Adaptive TTS: Few-Shot Speaker Adaptation Based on WaveNet

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/5500de11004c73c24c3f0872d7bfe5200eb76f6b9e3c4800108face7a045ffea.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-01-16

This ICLR 2019 paper proposes three few-shot adaptive TTS strategies, training a multi-speaker conditional WaveNet (200-dimensional speaker embeddings) as a prior model for fast adaptation: (i) SEA-Emb freezes the WaveNet core and only learns a new speaker embedding, (ii) SEA-All fine-tunes all parameters with SGD, and (iii) SEA-Enc predicts embeddings from demonstration audio via an auxiliary encoder network. Models were trained on LibriSpeech (~500 hours, 2302 speakers) and ~300 hours of private data, evaluated on the LibriSpeech test set (39 speakers) and a held-out VCTK subset (21 speakers). With only 10 seconds to a few minutes of adaptation audio, high naturalness was achieved: SEA-All reached a MOS of 4.13 on LibriSpeech with up to 5 minutes of data (real speech: 4.38), and a voice-similarity MOS of 3.97 on VCTK (real speech: 4.59); in speaker-verification evaluation, SEA-All's real/synthetic discrimination ROC AUC on VCTK was only 0.56, near chance. SEA-Enc requires no adaptation time but had the worst similarity; SEA-Emb needs 5–10k steps to optimize the embedding, and SEA-All adds 100–200 fine-tuning steps.

## Practical use

Provides an overview of meta-learning methods for few-shot voice cloning in the WaveNet era and its evaluation design; the comparison of SEA-Emb/SEA-All/SEA-Enc (naturalness MOS, similarity MOS, speaker verification EER, and real/synthetic discrimination AUC) serves as a reference baseline for low-data speaker adaptation, and its train-adapt-infer framework and embed-first-then-fine-tune-all approach are transferable to similar tasks.

## Evidence and limitations

Results are based on 16 kHz, high-quality clean speech recorded in controlled environments; the report explicitly excludes few-shot adaptation to noisy data. Training data and evaluation splits differ from contemporaneous systems (Jia et al., Arik et al., etc.), so comparisons are only approximate; even the best model remains perceptibly less similar than real speech, and the report notes that low data requirements heighten the risk of misuse for deepfake media.

[Source](https://arxiv.org/pdf/1809.10460)
