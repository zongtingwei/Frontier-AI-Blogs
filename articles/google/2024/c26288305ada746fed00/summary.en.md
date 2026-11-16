---
article_id: c26288305ada746fed00
source_content_hash: f68badc569c3bdb6fa7ce7926629759166045acc34349aa89c2e4cf97f84249f
source_summary_hash: 51b28a8c461bb2daa93df3a68db2eae9eec19e76555d2211ed6a173bdcbbbf32
generated_at: '2026-11-16T15:50:12+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Sparse autoencoders (SAEs) are an unsupervised method for learning
  a sparse decomposition of a
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 550594c327c51cf302de5229038e6141aac002dcc2d584e4dee784c8af83e2c1
---

# Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2

Google DeepMind trained and open-sourced Gemma Scope, a set of JumpReLU sparse autoencoders (SAEs) trained on every layer and sublayer (attention output, MLP output, and post-MLP residual stream) of the Gemma 2 2B and 9B pretrained models, plus some layers of the 27B model and partial residual-stream SAEs for 9B IT. The main release contains 400+ SAEs with over 30 million learned latents, each trained on 4B–16B tokens at roughly 20% of GPT-3's training compute, released under CC-BY-4.0 on HuggingFace; training used L0 regularization with a straight-through estimator for thresholds (ε=0.001, learning rate 7×10⁻⁵), supported by a shared-server buffering and distributed disk-read pipeline for high-throughput data. Evaluations using delta LM loss and FVU to measure the sparsity–fidelity tradeoff found residual-stream SAEs consistently have higher delta loss than MLP and attention SAEs, wider SAEs above 131K width reconstruct better but show signs of feature splitting, attention SAE reconstruction loss rises with sequence position while MLP SAEs peak around token 10, base-model SAEs reconstruct IT-model activations with delta loss close to IT SAEs, math data performs best and Europarl worst across The Pile subsets, and bfloat16 inference has negligible performance impact; the report also lists open problems for SAE correction, circuit analysis, and related directions.

## Practical use

Researchers can directly download the open SAE weights to do mechanistic interpretability work on Gemma 2 2B/9B/27B, such as circuit analysis, feature dictionary comparison, and SAE width/sparsity studies. The training details, infrastructure design, and open-problem list also serve as engineering and methodological references for training and evaluating SAEs, and Neuronpedia offers an interactive demo for quickly exploring latents.

## Evidence and limitations

SAE quality was evaluated on 2,048 sequences of length 1,024 drawn from the same distribution as the training data (Gemma 1 pretraining distribution), and the community has no agreed-upon SAE quality metric; 27B coverage is only partial, width combinations are incomplete, and IT-model SAEs cover only some 9B residual streams. FVU and delta loss findings are not fully consistent, and the report states that interpretability conclusions (e.g., feature splitting, latent interpretability comparisons) are reference-level findings, not causal proof of the model's true internal features.

[Source](https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)
