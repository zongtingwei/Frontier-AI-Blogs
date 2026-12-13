# Three Concrete Challenges and Two Hopes for the Safety of Unsupervised Elicitation

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/f50bf837c9ff7189a7005ca32e5e4e7a8ebd92d305c0f70b688ecd77933e9821.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-02-23

This report stress-tests unsupervised elicitation (UE, such as CCS, PCA probes, and ICM-style methods) and easy-to-hard generalization (E2H) on datasets closer to real-world conditions, using Llama 3.1 8B and 70B without chain-of-thought. Three stress-test categories were built: GSM8K, LIAR, and Civil Comments datasets with salient spurious features beyond truthfulness (sycophancy, punctuation, tense, political stance, toxicity); GSM8K and Ctrl-Z malicious bash command detection with severely imbalanced training sets (50%/99%/100% safe samples); and an 'impossible task' dataset mixing GSM8K math problems with normative political statements. Results: injecting sycophancy features drops accuracy by over 10 percentage points for most methods; with 99%/100% safe training samples, all methods except E2H achieve AUROC no higher than 0.75; all UE/E2H methods show relative confidence below 60% on normative political statements, meaning overconfidence on questions beyond their competence. Two improvement directions tested—multi-predictor ensembles and combining UE with E2H—only partially mitigate the degradation and do not reliably solve any challenge.

## Practical use

Useful for understanding the specific ways UE methods fail under realistic conditions like class imbalance, salient spurious features, and unanswerable questions; the open-source datasets and code (GitHub) can serve as stress-test benchmarks for designing and evaluating new UE/E2H methods, helping avoid overly optimistic conclusions from idealized datasets.

## Evidence and limitations

The report itself notes the UE and E2H methods covered are representative but not exhaustive, and SFT-based or weak-to-strong generalization methods were not tested. Some constructed datasets (e.g., mixing GSM8K with political statements) are not fully realistic, with distribution shift letting some methods distinguish samples by data source; conclusions rest on Llama 3.1 8B/70B and specific datasets, so may not generalize to other models or deployment settings, and ensemble/combination methods only partially mitigate rather than solve the problems.

[Source](https://arxiv.org/pdf/2602.20400)
