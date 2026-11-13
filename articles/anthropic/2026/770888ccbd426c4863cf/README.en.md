# 3 Challenges and 2 Hopes for the Safety of Unsupervised Elicitation

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-03-05

The research stress-tests unsupervised knowledge elicitation and easy-to-hard generalization across salient-but-truth-irrelevant features, training-set class imbalance, and tasks requiring expressed uncertainty. Using Llama 3.1 base models, the authors compare prompting and linear probing, and try ensembling predictors and combining unsupervised with simple-task supervision signals. The new methods occasionally improve results, but none reliably handles all three challenges, and some misidentify political leaning or data source as the target concept.

## Practical use

Offers stress-test design references for research on supervising models without reliable labels, suggesting evaluations cover rare failures, confounded features, and mis-calibrated confidence.

## Evidence and limitations

Experiments don't cover SFT, weak-to-strong generalization, or models deliberately interfering with elicitation; some mixed-data setups involve unrealistic distribution shifts, so the findings don't refute all unsupervised methods.

[Source](https://alignment.anthropic.com/2026/challenges-hopes)
