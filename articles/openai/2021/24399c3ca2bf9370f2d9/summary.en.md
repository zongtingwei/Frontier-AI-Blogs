---
article_id: 24399c3ca2bf9370f2d9
source_content_hash: 9aa563baad9489a15a50596d9e142ff09c11d86b2c3e4e2fb508452a9640c497
source_summary_hash: 3057a8c87c52484a86e1f6c116007cec28d2a6032cab1c8335805d67b6687b90
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We propose training verifiers to evaluate the correctness of model
  generated
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:09+00:00'
  input_hash: 33b8e135856007cdb4ccf9545995755eaa8d0c6f71209dbbd5d5927dad90d559
---

# Training Verifiers to Improve Math Word Problem Solving

The report introduces GSM8K, approximately 8,500 human-written and reviewed grade-school math word problems split into about 7,500 training and 1,000 test questions, typically requiring two to eight basic arithmetic steps and accompanied by natural-language solutions; experiments initialize models from GPT-3, add calculator annotations and test-time calculator support, and compare single-sample generation with verification of multiple candidates. After fine-tuning the generator for two epochs, the method samples 100 solutions per training question, labels them solely by final-answer correctness, and trains a separate verifier for one epoch with an auxiliary language-modeling objective to predict the entire solution's correctness at each token; selecting the highest-scoring of 100 test candidates lets the 6-billion-parameter verification approach slightly outperform a fine-tuned 175-billion-parameter single-sample baseline on the full training set, a performance gain the report describes as roughly equivalent to scaling the model by 30 times, with larger gains as training data increases. Ablations show that token-level prediction overfits less than whole-solution prediction, auxiliary language modeling and residual dropout help, and scaling the generator is more effective than scaling the verifier; however, verification does not help on small datasets, performance declines beyond roughly 400 candidates in the 6-billion-parameter experiment, and correct final answers can conceal faulty reasoning, so verifier scores are not rigorous mathematical proofs.

## Practical use

The study provides an experimental reference for multiple-candidate generation, answer ranking, and allocation of test-time computation. Its ablations on dataset size, generator and verifier capacity, candidate count, and regularization help distinguish insufficient generation coverage from verification errors.

## Evidence and limitations

Conclusions primarily concern GSM8K and calculator-assisted GPT-3 experiments and do not directly extend to more complex mathematical reasoning; the roughly 30-fold comparison concerns specific performance results, not computational savings. The 175-billion-parameter verification result comes from one run, data review still found disagreements in about 1.7% of questions, and the original calculator implementation contained a minor bug whose correction reportedly improved full-training-set verification performance by about 1%.

[Source](https://arxiv.org/pdf/2110.14168)
