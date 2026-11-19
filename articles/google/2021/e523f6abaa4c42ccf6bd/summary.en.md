---
article_id: e523f6abaa4c42ccf6bd
source_content_hash: e6d34854cfe938aff97cc2e48e5b21f29b89ad544530c979cd3c2dc9ccf88df7
source_summary_hash: 4ad05c0abab1efa1690685e4ed4e7ea50989a7ea0172e9c7699b1deaa64ae91f
generated_at: '2026-11-19T05:33:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Measuring and Improving Model-Moderator Collaboration using
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:34:19+00:00'
  input_hash: 53423f2e24109c345a3f38e109ac31722bdd413343c5048e8f456f028975b895
---

# Measuring and Improving Model-Moderator Collaboration using Uncertainty Estimation

The CoToMoD report studies human-model collaborative moderation of toxic comments, proposing external metrics Oracle-Model Collaborative Accuracy and AUC (OC-Acc/OC-AUC) plus an internal Review Efficiency metric to quantify collaborative performance under limited human moderation capacity. The benchmark trains/tests on Wikipedia Talk (about 9.6% toxic) and deploys on CivilComments news-site comments (about 2.5% toxic), creating distribution shift and class imbalance; BERT-based comparisons cover Deterministic, MC Dropout, Deep Ensemble, SNGP, and SNGP Ensemble with cross-entropy and focal loss. Uncertainty-score-based moderation strategies consistently outperformed toxicity-score-based ones across models and moderation capacities (0.1%–20%), yielding over 30% absolute improvement in model use of human reviewers and roughly 0.01 and 0.05 gains in AUROC and AUPRC, while a marked test-to-deployment drop was observed (predicted AUROC down about 0.28, calibration AUPRC down about 0.05).

## Practical use

Provides metrics and strategies for designing human-model moderation systems: OC-Acc/OC-AUC and Review Efficiency directly evaluate collaboration under capacity limits, and uncertainty ranking can replace toxicity-score ranking for prioritizing reviews; code is open-sourced in the toxic_comments directory of the uncertainty-baselines repository.

## Evidence and limitations

The experiments are simulated computational evaluations assuming human reviewers are perfect oracles, without testing real moderators; data are limited to two English corpora (Wikipedia Talk and CivilComments), with distribution shift simulated via time and topic differences. The report also notes that dataset bias, focal loss's calibration side effects, and communicating uncertainty to moderators require further study.

[Source](https://aclanthology.org/2021.woah-1.5.pdf)
