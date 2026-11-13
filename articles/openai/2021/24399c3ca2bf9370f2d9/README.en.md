# Training Verifiers to Improve Math Word Problem Solving

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/a52417d8fcd006de882e3b404850e2cc4246815828897c18c6ce6c7a448985a4.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2021-11-18

The report introduces GSM8K, approximately 8,500 human-written and reviewed grade-school math word problems split into about 7,500 training and 1,000 test questions, typically requiring two to eight basic arithmetic steps and accompanied by natural-language solutions; experiments initialize models from GPT-3, add calculator annotations and test-time calculator support, and compare single-sample generation with verification of multiple candidates. After fine-tuning the generator for two epochs, the method samples 100 solutions per training question, labels them solely by final-answer correctness, and trains a separate verifier for one epoch with an auxiliary language-modeling objective to predict the entire solution's correctness at each token; selecting the highest-scoring of 100 test candidates lets the 6-billion-parameter verification approach slightly outperform a fine-tuned 175-billion-parameter single-sample baseline on the full training set, a performance gain the report describes as roughly equivalent to scaling the model by 30 times, with larger gains as training data increases. Ablations show that token-level prediction overfits less than whole-solution prediction, auxiliary language modeling and residual dropout help, and scaling the generator is more effective than scaling the verifier; however, verification does not help on small datasets, performance declines beyond roughly 400 candidates in the 6-billion-parameter experiment, and correct final answers can conceal faulty reasoning, so verifier scores are not rigorous mathematical proofs.

## Practical use

The study provides an experimental reference for multiple-candidate generation, answer ranking, and allocation of test-time computation. Its ablations on dataset size, generator and verifier capacity, candidate count, and regularization help distinguish insufficient generation coverage from verification errors.

## Evidence and limitations

Conclusions primarily concern GSM8K and calculator-assisted GPT-3 experiments and do not directly extend to more complex mathematical reasoning; the roughly 30-fold comparison concerns specific performance results, not computational savings. The 175-billion-parameter verification result comes from one run, data review still found disagreements in about 1.7% of questions, and the original calculator implementation contained a minor bug whose correction reportedly improved full-training-set verification performance by about 1%.

[Source](https://arxiv.org/pdf/2110.14168)
