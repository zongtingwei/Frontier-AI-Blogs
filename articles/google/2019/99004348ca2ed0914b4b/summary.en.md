---
article_id: 99004348ca2ed0914b4b
source_content_hash: cc2176a19004dda6fc4f7eacff353f18dfebded801e27b2b98887ea8280eaecc
source_summary_hash: 9ed8b3928f98fe0da725eb82fe7cefba3dc477025c4010cdb04dc8ea67ce4755
generated_at: '2026-11-16T15:50:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: adapting the multi-speaker neural network to new speakers, obtaining
  state-of-the-art results in both sample naturalness
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:39+00:00'
  input_hash: 667d40c1d57b5be03ac2f845c0e8487fef6614fd8051791d4cde79194b84477c
---

# Sample Efficient Adaptive TTS: Few-Shot Speaker Adaptation Based on WaveNet

This ICLR 2019 paper proposes three few-shot adaptive TTS strategies, training a multi-speaker conditional WaveNet (200-dimensional speaker embeddings) as a prior model for fast adaptation: (i) SEA-Emb freezes the WaveNet core and only learns a new speaker embedding, (ii) SEA-All fine-tunes all parameters with SGD, and (iii) SEA-Enc predicts embeddings from demonstration audio via an auxiliary encoder network. Models were trained on LibriSpeech (~500 hours, 2302 speakers) and ~300 hours of private data, evaluated on the LibriSpeech test set (39 speakers) and a held-out VCTK subset (21 speakers). With only 10 seconds to a few minutes of adaptation audio, high naturalness was achieved: SEA-All reached a MOS of 4.13 on LibriSpeech with up to 5 minutes of data (real speech: 4.38), and a voice-similarity MOS of 3.97 on VCTK (real speech: 4.59); in speaker-verification evaluation, SEA-All's real/synthetic discrimination ROC AUC on VCTK was only 0.56, near chance. SEA-Enc requires no adaptation time but had the worst similarity; SEA-Emb needs 5–10k steps to optimize the embedding, and SEA-All adds 100–200 fine-tuning steps.

## Practical use

Provides an overview of meta-learning methods for few-shot voice cloning in the WaveNet era and its evaluation design; the comparison of SEA-Emb/SEA-All/SEA-Enc (naturalness MOS, similarity MOS, speaker verification EER, and real/synthetic discrimination AUC) serves as a reference baseline for low-data speaker adaptation, and its train-adapt-infer framework and embed-first-then-fine-tune-all approach are transferable to similar tasks.

## Evidence and limitations

Results are based on 16 kHz, high-quality clean speech recorded in controlled environments; the report explicitly excludes few-shot adaptation to noisy data. Training data and evaluation splits differ from contemporaneous systems (Jia et al., Arik et al., etc.), so comparisons are only approximate; even the best model remains perceptibly less similar than real speech, and the report notes that low data requirements heighten the risk of misuse for deepfake media.

[Source](https://arxiv.org/pdf/1809.10460)
