# PATE: Protecting Training-Data Privacy through Teacher Ensembles and Semi-Supervised Knowledge Transfer

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/17bae267d8ad7183b5c1e2e0bea8b090c95d03dfb2594e65a51039040431be18.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2017-03-03

The report introduces PATE, which partitions sensitive training data into disjoint subsets, trains a teacher on each, adds Laplace noise to class vote counts, and releases only the winning label to train a student on nonsensitive unlabeled data; teachers and their parameters remain private, while student parameters may be released and subsequent student queries incur no further privacy loss for this training data. Its generative variant, PATE-G, uses GAN-based semi-supervised learning to reduce teacher queries and a moments-accountant analysis exploiting teacher agreement to tighten privacy bounds: with 250 teachers, the MNIST student achieves 98.00% accuracy with 100 label queries and a (2.04, 10⁻⁵) differential privacy bound, while the SVHN student achieves 90.66% with 1,000 queries and an (8.19, 10⁻⁶) bound, compared with nonprivate baselines of 99.18% and 92.80%. Appendix experiments with random forests on Adult and diabetes readmission data show broader applicability, but the image experiments require additional nonsensitive data, final MNIST evaluation uses only 1,000 examples, and reported privacy budgets exclude the additional cost of safely releasing data-dependent budget estimates.

## Practical use

The work supports comparisons between teacher-ensemble knowledge transfer and directly private training, especially how teacher count, voting agreement, and label-query volume jointly affect accuracy and privacy budgets. The random-forest experiments provide a methodological reference for tasks beyond neural networks.

## Evidence and limitations

The formal adjacency relation concerns changes to one training example, so it does not directly provide user-level protection when one user contributes multiple records, and sufficient data are needed to support many disjoint training subsets. Medical-data results are retrospective classification evaluations rather than clinical outcome validation, while differences in baselines and test splits also limit comparisons.

[Source](https://arxiv.org/pdf/1610.05755)
