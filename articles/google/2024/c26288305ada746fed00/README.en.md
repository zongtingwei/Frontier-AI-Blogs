# Gemma Scope: Open Sparse Autoencoders Everywhere All At Once on Gemma 2

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/376f9103dc9ac159c29c4f66813babd6e38695891eead176ba9f4505dbdc881e.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-08-09

Google DeepMind trained and open-sourced Gemma Scope, a set of JumpReLU sparse autoencoders (SAEs) trained on every layer and sublayer (attention output, MLP output, and post-MLP residual stream) of the Gemma 2 2B and 9B pretrained models, plus some layers of the 27B model and partial residual-stream SAEs for 9B IT. The main release contains 400+ SAEs with over 30 million learned latents, each trained on 4B–16B tokens at roughly 20% of GPT-3's training compute, released under CC-BY-4.0 on HuggingFace; training used L0 regularization with a straight-through estimator for thresholds (ε=0.001, learning rate 7×10⁻⁵), supported by a shared-server buffering and distributed disk-read pipeline for high-throughput data. Evaluations using delta LM loss and FVU to measure the sparsity–fidelity tradeoff found residual-stream SAEs consistently have higher delta loss than MLP and attention SAEs, wider SAEs above 131K width reconstruct better but show signs of feature splitting, attention SAE reconstruction loss rises with sequence position while MLP SAEs peak around token 10, base-model SAEs reconstruct IT-model activations with delta loss close to IT SAEs, math data performs best and Europarl worst across The Pile subsets, and bfloat16 inference has negligible performance impact; the report also lists open problems for SAE correction, circuit analysis, and related directions.

## Practical use

Researchers can directly download the open SAE weights to do mechanistic interpretability work on Gemma 2 2B/9B/27B, such as circuit analysis, feature dictionary comparison, and SAE width/sparsity studies. The training details, infrastructure design, and open-problem list also serve as engineering and methodological references for training and evaluating SAEs, and Neuronpedia offers an interactive demo for quickly exploring latents.

## Evidence and limitations

SAE quality was evaluated on 2,048 sequences of length 1,024 drawn from the same distribution as the training data (Gemma 1 pretraining distribution), and the community has no agreed-upon SAE quality metric; 27B coverage is only partial, width combinations are incomplete, and IT-model SAEs cover only some 9B residual streams. FVU and delta loss findings are not fully consistent, and the report states that interpretability conclusions (e.g., feature splitting, latent interpretability comparisons) are reference-level findings, not causal proof of the model's true internal features.

[Source](https://storage.googleapis.com/gemma-scope/gemma-scope-report.pdf)
