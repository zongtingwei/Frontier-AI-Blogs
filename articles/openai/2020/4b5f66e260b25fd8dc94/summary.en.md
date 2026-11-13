---
article_id: 4b5f66e260b25fd8dc94
source_content_hash: a99838279eac1db44b9aa9380333bf9ae12c993e4bbea877a3c3e94aacf5e409
source_summary_hash: 22d8c1a8f68b4658be77bef22f8e23d925d28822f00d73ec6efaffb588c4dba5
generated_at: '2026-11-13T15:53:28+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Training a value function gives an opportunity to the model to learn
  from its errors
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: 989482d317768b4c361d1fffdbc7fc1ed0a373ec67f25e3c142d82c48f80a245
---

# GPT-f: Automated Theorem Proving with Generative Language Models and Formal Verification

The report introduces GPT-f, an automated prover and interactive assistant for Metamath, training a decoder-only Transformer on approximately 38,000 theorems and 3 million proof steps to generate theorem applications and variable substitutions directly from goals, construct proofs through backward search and formal verification, and incorporate small amounts of synthetic arithmetic and ring-equality data. Comparisons of model size, pretraining, and search strategies show that WebMath pretraining raises a 700-million-parameter model's validation proof success rate from 31.58% when trained from scratch to 42.56%, while jointly training proof-step generation and provability prediction on solved and unsolved search-generated subgoals raises it to 47.21% after two iterations; scaling pretrained models to 1.5 billion parameters does not further improve validation performance. Increasing search to 32 attempts per theorem and 256 goal expansions per attempt yields 56.22% success on the held-out test set, versus the cited MetaGen-IL result of 21.16%; the authors also contributed 23 shortened proofs to the Metamath library and used the assistant to formalize more than 200 theorems and exercises, demonstrating proof generation and human assistance within a specific formal system.

## Practical use

The study provides a concrete reference for verifiable reasoning systems that connect language-model generation, formal verification, search feedback, and value-function training, with ablations separating the effects of pretraining, synthetic data, and inference compute budgets. It also demonstrates shortening existing proofs, generating low-level proof steps, and assisting theorem retrieval.

## Evidence and limitations

Results mainly concern Metamath's set.mm library and specified synthetic tasks, without establishing transfer to other formal systems or general mathematical reasoning; comparisons with prior methods differ in architecture, parameter count, and training and test compute, so improvements cannot be attributed solely to Transformers. Search is expensive, reportedly requiring about 20,000 V100 GPU-hours per round of proof sampling over the full training set, iterative training is sensitive to overfitting, and Metamath's lack of high-level tactics often leads to long proofs.

[Source](https://arxiv.org/pdf/2009.03393)
