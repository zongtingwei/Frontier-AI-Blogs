---
article_id: 45ffd14e8713c68fc9f1
source_content_hash: 9133545056251756bd27b15e37b9042e682f561d5742bcf844813ddec7da5b18
source_summary_hash: 578abfc88efa5ee0b8796e34513f2d2bbf2d6203df88178fbe5dd085dddb5ae2
generated_at: '2026-11-16T15:50:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: a metric, counterfactual token fairness (CTF), for measuring
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:48+00:00'
  input_hash: 51d06ae5d1d126dc910104caf0f01381783bbd6017379075d8778505857a35d1
---

# Counterfactual Fairness in Text Classification through Robustness

This technical report studies counterfactual fairness in text classification, generating counterfactual samples by swapping identity terms (e.g., gay for straight) and defining a computable metric, counterfactual token fairness (CTF), to measure a model's sensitivity to such swaps. The authors compare three approaches: blindness (replacing all identity terms with IDENTITY), counterfactual augmentation (adding counterfactual samples to training data), and counterfactual logit pairing (CLP, adding a penalty on logit differences between counterfactual pairs to the loss). Experiments use a Kaggle toxicity classification dataset of 160K Wikipedia comments, evaluated with 50 identity terms (35 training terms, 12 held-out terms). Results show blindness reduces the CTF gap to 0 but cannot handle asymmetric counterfactuals and generalizes poorly; CLP (λ≥1) reduces the CTF gap on non-toxic comments to within about 0.007 and generalizes somewhat to held-out terms (gap 0.076 at λ=5 vs. baseline 0.091); all methods keep AUC stable at 0.962–0.964 without hurting overall accuracy, though they differ in trade-offs between TPR gap and TNR gap. The report also discusses asymmetric counterfactuals (e.g., comments attacking vulnerable groups should not be required to have identical predictions) and identification heuristics.

## Practical use

Useful for understanding and practicing fairness evaluation and debiasing of text classifiers, especially toxicity/content moderation models: the CTF metric directly quantifies prediction differences from identity-term swaps, CLP serves as a reference implementation for fairness regularization, and the trade-off tables (CTF gap, TPR/TNR gap, AUC) support method selection by business priorities.

## Evidence and limitations

Results are based on Wikipedia comment toxicity classification and synthetic template sentences; methods cover only single-token identity swaps (with a few bigram evaluations), not general counterfactual fairness. CLP equalizes predictions for asymmetric counterfactuals, lowering TPR for identifying toxic comments; gaps on held-out terms remain notably larger than on training terms; asymmetric counterfactual identification relies on heuristics, and excluding toxic comments does not cover all cases.

[Source](https://arxiv.org/pdf/1809.10610)
