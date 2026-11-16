# Qwen-Scope: Turning Sparse Features into Development Tools for Large Language Models

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/0dc04335f4d2c8a742d4672307986d7cdba488f57754163f423ec1167692f6ba.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-05-13

Qwen-Scope is an open-source suite of sparse autoencoders (SAEs) for the Qwen model family: 14 sets of SAE weights covering 7 model variants from the Qwen3 and Qwen3.5 series (both dense and MoE), trained on every transformer layer of each backbone at 16–64x hidden width, using Top-k (50 or 100) activation and auxiliary losses to reduce dead features. The report shows SAEs going beyond post-hoc analysis into four development workflows: (1) inference-time steering to control language, concepts and style without weight changes, e.g. suppressing Chinese features to remove language mixing in English replies or activating classical-Chinese features for style transfer; (2) evaluation analysis, using feature coverage as a performance-free proxy for benchmark redundancy and similarity, with Spearman correlation of about 0.85 with performance-based redundancy across 17 benchmarks, and finding MATH covers 63% of GSM8K's features; (3) data-centric workflows, where a few toxicity preference features enable multilingual toxicity classification (English F1 above 0.90) with ~99% performance recoverable from 10% of the discovery data, and feature-driven safety data synthesis reaching 99.74% target feature coverage, with 4k real + 4k synthetic safety samples achieving safety accuracy (77.75) close to a 120k pure-safety-data setup; (4) post-training optimization, where SASFT suppresses language features via an auxiliary loss, cutting code-switching rates by over 50% in most settings, and SAE steering in DAPO RL synthesizes rare repetition negative samples to substantially reduce repetition rates.

## Practical use

Shows how SAE features can serve as a reusable representation-level interface for concrete workflows: model debugging, benchmark pruning, multilingual toxicity detection, safety data synthesis, code-switching suppression in SFT, and repetition reduction in RL. The released layer-wise SAE weights also provide a starting point for mechanistic interpretability research on the Qwen3/3.5 series.

## Evidence and limitations

All results are based on Qwen3/Qwen3.5 models and the authors' own training data at publication time; the Qwen3.5-27B SAE was trained on the instruct variant, the rest on base models. Feature redundancy and coverage are only representation-level proxies not guaranteed to equal downstream behavior improvements; cross-lingual toxicity feature transfer decays with language distance (weaker for Amharic, Chinese, etc.); suppressing repetition features also affects benign repetition, so training-time suppression was not adopted, gains on general capability vary by task with some benchmark regressions; and the company-reported evaluation and efficiency results have not been independently verified.

[Source](https://arxiv.org/pdf/2605.11887)
