# Counterfactual Fairness in Text Classification through Robustness

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/f8229e4dc31682afcf7044b366ebd480a4af4133633ef38398ff316d192b15a6.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2019-02-13

This technical report studies counterfactual fairness in text classification, generating counterfactual samples by swapping identity terms (e.g., gay for straight) and defining a computable metric, counterfactual token fairness (CTF), to measure a model's sensitivity to such swaps. The authors compare three approaches: blindness (replacing all identity terms with IDENTITY), counterfactual augmentation (adding counterfactual samples to training data), and counterfactual logit pairing (CLP, adding a penalty on logit differences between counterfactual pairs to the loss). Experiments use a Kaggle toxicity classification dataset of 160K Wikipedia comments, evaluated with 50 identity terms (35 training terms, 12 held-out terms). Results show blindness reduces the CTF gap to 0 but cannot handle asymmetric counterfactuals and generalizes poorly; CLP (λ≥1) reduces the CTF gap on non-toxic comments to within about 0.007 and generalizes somewhat to held-out terms (gap 0.076 at λ=5 vs. baseline 0.091); all methods keep AUC stable at 0.962–0.964 without hurting overall accuracy, though they differ in trade-offs between TPR gap and TNR gap. The report also discusses asymmetric counterfactuals (e.g., comments attacking vulnerable groups should not be required to have identical predictions) and identification heuristics.

## Practical use

Useful for understanding and practicing fairness evaluation and debiasing of text classifiers, especially toxicity/content moderation models: the CTF metric directly quantifies prediction differences from identity-term swaps, CLP serves as a reference implementation for fairness regularization, and the trade-off tables (CTF gap, TPR/TNR gap, AUC) support method selection by business priorities.

## Evidence and limitations

Results are based on Wikipedia comment toxicity classification and synthetic template sentences; methods cover only single-token identity swaps (with a few bigram evaluations), not general counterfactual fairness. CLP equalizes predictions for asymmetric counterfactuals, lowering TPR for identifying toxic comments; gaps on held-out terms remain notably larger than on training terms; asymmetric counterfactual identification relies on heuristics, and excluding toxic comments does not cover all cases.

[Source](https://arxiv.org/pdf/1809.10610)
