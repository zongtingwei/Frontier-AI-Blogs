# PaLM: Scaling Language Modeling with Pathways

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/1e88f1f3027cd1abecb1713c1c08a89137c7730582549ec7ca78ca329f3f975d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces PaLM, a 540B-parameter densely activated decoder-only Transformer trained on 780B tokens of high-quality text (50% multilingual social media conversations, 27% filtered webpages, 13% books, 5% GitHub code, 4% Wikipedia, 1% news; ~22% non-English). Training used the Pathways system across 6144 TPU v4 chips in two Pods without pipeline parallelism, achieving 46.2% model FLOPs utilization and 57.8% hardware FLOPs utilization. The architecture uses SwiGLU activations, parallel layers, multi-query attention, RoPE embeddings, shared input/output embeddings, no biases, and a 256k SentencePiece vocabulary. Evaluations show PaLM beats prior state of the art on 28 of 29 English NLP benchmarks in few-shot settings, exceeds average human score on BIG-bench at 5-shot with discontinuous scale-driven jumps on ~25% of tasks, reaches 58% on GSM8K with 8-shot chain-of-thought prompting plus a calculator, 88.4% HumanEval pass@100 (PaLM-Coder), and surpasses some supervised baselines in English-German/French translation. The report also analyzes memorization (2.4% exact 50-token continuation rate on training data for the 540B model), data contamination (10/29 English benchmarks partially contaminated, with no systematic inflation on clean subsets), bias and toxicity (high co-occurrence of words like 'terrorist' in Islam-related prompt completions, toxicity strongly correlated with prompt toxicity), and provides a datasheet, model card, and energy estimate (~271.43 tCO2e net training emissions).

## Practical use

A key reference for large-model training engineering: it details pipeline-free cross-Pod parallelism (12-way model parallelism plus 256-way fully sharded data parallelism), MFU definitions and computation, and practical mitigation of loss spikes (rolling back ~100 steps and skipping 200–500 batches). Comparisons across three scales (8B/62B/540B) support study of scaling effects and emergent discontinuous capabilities, and the chain-of-thought, few-shot reasoning, code generation, memorization, and contamination analysis methods can be reused in later evaluation design.

## Evidence and limitations

All results are official self-reported figures tied to the benchmarks and contemporaneous comparison models (GPT-3, Gopher, Chinchilla, etc.); the bias and toxicity analysis covers only English data, and the report notes fairness benchmarks lack standardization with unmeasurable risks. Code correctness is judged by few test cases and may overestimate performance, the BIG-bench human comparison rests on ~10 crowdworkers, loss spike causes were not identified and mitigation is empirical, and the reported numbers reflect the report's release, not the model's current state.

[Source](https://arxiv.org/pdf/2204.02311)
