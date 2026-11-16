---
article_id: 081abc2d91854c5012a7
source_content_hash: ed794265e9198fdeaecba661cf3d43ca82c9618aa5d8c6793b4ff1017b984c4e
source_summary_hash: 62fd631b644e4ca5a9178c02656eb7e64aec98e8b5e8c6982719f47d9d520eca
generated_at: '2026-11-16T15:50:15+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: trained on a large dataset of 313 million two-second long audio clips
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:51+00:00'
  input_hash: 100ab0cc33fe9489c3cf9b3d5d024dcbecf1fb9b377fa4490bc83b45ef310b12
---

# HeAR - Health Acoustic Representations

HeAR is a self-supervised deep learning system for health acoustics. It comprises a multi-label CNN detector for six event types (cough, baby cough, breathing, throat clearing, laughter, speech) and a ViT-L audio encoder trained with masked autoencoding (MAE), masking 75% of 16x16 spectrogram patches and reconstructing them with an 8-layer transformer decoder. Training used YT-NS, 313 million two-second clips (~174,000 hours) filtered from ~3 billion public YouTube videos, trained for 950k steps at batch size 4096. Evaluation with linear probes on frozen embeddings covered 33 tasks across 6 datasets (FSD50K, FluSense, CoughVID, Coswara, the CIDRZ tuberculosis cohort, SpiroSmart): 13 acoustic event detection, 14 cough inference (COVID, TB, chest X-ray abnormality, sex, smoking, age, BMI), and 6 lung function inference tasks. HeAR ranked first with mean reciprocal rank (MRR) 0.708, topping 17 tasks, including cough inference MRR 0.812 and lung function MRR 0.833; CLAP was best on event detection (MRR 0.846) with HeAR second (0.538). HeAR was also stable across unseen recording devices (OOD device MRR 0.743 vs. next-best CLAP 0.497) and kept a high rank using only 6.25% of training data.

## Practical use

Shows how MAE self-supervised learning can be applied to non-semantic health acoustics (coughs, breath sounds) to obtain transferable audio embeddings. The linear-probe benchmark setup, cross-device generalization experiments, and data-efficiency analysis offer references for designing health audio models and downstream tasks in low-label settings.

## Evidence and limitations

Evaluation used linear probes rather than full fine-tuning, possibly underestimating best achievable performance; small, class-imbalanced samples gave wide confidence intervals, limiting statistically significant conclusions. CIDRZ and SpiroSmart populations had high disease prevalence, so results may not generalize to general populations; HeAR handles only two-second clips, limiting long-audio detection (performance drops on FSD50K with sequence length); possible FluSense/YT-NS overlap may inflate results; TB and COVID classification are research evaluations requiring further validation before clinical use, and embeddings contain sex information so later models need sex-stratified bias assessment.

[Source](https://arxiv.org/pdf/2403.02522)
