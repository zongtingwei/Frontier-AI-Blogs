# Measuring and Improving Model-Moderator Collaboration using Uncertainty Estimation

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/03bcbd57b4475aa6bf20fcb0564bf5b22bb26e4ce1c24ca7d4ec59f1542f71a8.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-08-06

The CoToMoD report studies human-model collaborative moderation of toxic comments, proposing external metrics Oracle-Model Collaborative Accuracy and AUC (OC-Acc/OC-AUC) plus an internal Review Efficiency metric to quantify collaborative performance under limited human moderation capacity. The benchmark trains/tests on Wikipedia Talk (about 9.6% toxic) and deploys on CivilComments news-site comments (about 2.5% toxic), creating distribution shift and class imbalance; BERT-based comparisons cover Deterministic, MC Dropout, Deep Ensemble, SNGP, and SNGP Ensemble with cross-entropy and focal loss. Uncertainty-score-based moderation strategies consistently outperformed toxicity-score-based ones across models and moderation capacities (0.1%–20%), yielding over 30% absolute improvement in model use of human reviewers and roughly 0.01 and 0.05 gains in AUROC and AUPRC, while a marked test-to-deployment drop was observed (predicted AUROC down about 0.28, calibration AUPRC down about 0.05).

## Practical use

Provides metrics and strategies for designing human-model moderation systems: OC-Acc/OC-AUC and Review Efficiency directly evaluate collaboration under capacity limits, and uncertainty ranking can replace toxicity-score ranking for prioritizing reviews; code is open-sourced in the toxic_comments directory of the uncertainty-baselines repository.

## Evidence and limitations

The experiments are simulated computational evaluations assuming human reviewers are perfect oracles, without testing real moderators; data are limited to two English corpora (Wikipedia Talk and CivilComments), with distribution shift simulated via time and topic differences. The report also notes that dataset bias, focal loss's calibration side effects, and communicating uncertainty to moderators require further study.

[Source](https://aclanthology.org/2021.woah-1.5.pdf)
