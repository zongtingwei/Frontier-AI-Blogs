# HeAR - Health Acoustic Representations

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/7232eb80ee17d2b2186ea1627bcfa1d7e2695a58debbce80a90ea2fec97d28c7.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-03-04

HeAR is a self-supervised deep learning system for health acoustics. It comprises a multi-label CNN detector for six event types (cough, baby cough, breathing, throat clearing, laughter, speech) and a ViT-L audio encoder trained with masked autoencoding (MAE), masking 75% of 16x16 spectrogram patches and reconstructing them with an 8-layer transformer decoder. Training used YT-NS, 313 million two-second clips (~174,000 hours) filtered from ~3 billion public YouTube videos, trained for 950k steps at batch size 4096. Evaluation with linear probes on frozen embeddings covered 33 tasks across 6 datasets (FSD50K, FluSense, CoughVID, Coswara, the CIDRZ tuberculosis cohort, SpiroSmart): 13 acoustic event detection, 14 cough inference (COVID, TB, chest X-ray abnormality, sex, smoking, age, BMI), and 6 lung function inference tasks. HeAR ranked first with mean reciprocal rank (MRR) 0.708, topping 17 tasks, including cough inference MRR 0.812 and lung function MRR 0.833; CLAP was best on event detection (MRR 0.846) with HeAR second (0.538). HeAR was also stable across unseen recording devices (OOD device MRR 0.743 vs. next-best CLAP 0.497) and kept a high rank using only 6.25% of training data.

## Practical use

Shows how MAE self-supervised learning can be applied to non-semantic health acoustics (coughs, breath sounds) to obtain transferable audio embeddings. The linear-probe benchmark setup, cross-device generalization experiments, and data-efficiency analysis offer references for designing health audio models and downstream tasks in low-label settings.

## Evidence and limitations

Evaluation used linear probes rather than full fine-tuning, possibly underestimating best achievable performance; small, class-imbalanced samples gave wide confidence intervals, limiting statistically significant conclusions. CIDRZ and SpiroSmart populations had high disease prevalence, so results may not generalize to general populations; HeAR handles only two-second clips, limiting long-audio detection (performance drops on FSD50K with sequence length); possible FluSense/YT-NS overlap may inflate results; TB and COVID classification are research evaluations requiring further validation before clinical use, and embeddings contain sex information so later models need sex-stratified bias assessment.

[Source](https://arxiv.org/pdf/2403.02522)
