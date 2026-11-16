# Kewpie Uses TensorFlow to Detect Defective Food Ingredients

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2017.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2017-07-25

Kewpie describes using TensorFlow for food-ingredient quality inspection, beginning with diced potatoes used in baby food and feeding more than 18,000 production-line photographs into the system. The team framed the task as unsupervised anomaly detection: the model learned acceptable ingredients and flagged mismatches. In a prototype test at the Tosu Plant, the system reportedly identified defective ingredients with near-perfect accuracy, while trained staff continued to review the output.

## Practical use

The case provides a reference for anomaly detection based on normal samples when defective examples are scarce, ingredient varieties are numerous, and inspection must run at conveyor-belt speed, with human review retained for quality control.

## Evidence and limitations

“Near-perfect accuracy” is Kewpie’s account of an early prototype; the post gives no dataset split, false-positive or false-negative rates, baseline comparison, or independent validation. The example focused mainly on diced potatoes and cannot be generalized to other ingredients or plants.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-ai-can-help-make-safer-baby-food-and-other-products)
