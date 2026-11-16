# Qwen-Scope: Turning Sparse Features into Development Tools for Large Language Models

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/7c6b649be63cc27566297be11b6bd3dfbd616cc8240e343a2ebe91886655f5ad.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-30

The Qwen team released the open-source SAE suite Qwen-Scope, covering all transformer layers of 7 Qwen3 and Qwen3.5 model variants (dense and MoE) with 14 groups of SAE weights, expansion factors of 16x or 64x hidden dimension, Top-k of 50 or 100, and auxiliary losses to reduce dead features during training. The report demonstrates four applications: (1) inference-time feature steering, e.g., suppressing Chinese features to fix unintended language mixing in English responses or activating Classical Chinese features for style transfer; (2) evaluation analysis, using feature coverage as an evaluation-free proxy for benchmark redundancy and similarity, with Spearman correlation of ~0.85 against performance-based redundancy across 17 benchmarks; (3) data workflows, where a few SAE features suffice to build a multilingual toxicity classifier (English F1 above 0.90, retaining ~99% performance with only 10% of discovery data), and feature-driven safety data synthesis reaches 99.74% target feature coverage at matched budget, with 4k feature-driven synthetic plus 4k real safety data achieving safety accuracy of 77.75, close to a 120k pure-safety-data setting; (4) post-training optimization, where SASFT suppresses language features via auxiliary loss and reduces code-switching rates by over 50% in most settings on Gemma-2, Llama-3.1, and Qwen3, and SAE-steered synthesis of rare negative samples in RL significantly speeds up repetition-rate reduction on Qwen3-1.7B/8B/30B-A3.

## Practical use

Provides open-source SAE weights and four reusable pipelines for Qwen-model interpretability research and engineering: diagnosing and fixing bad generations, evaluation-free analysis of benchmark redundancy and overlap to slim evaluation suites, low-cost multilingual toxicity classifiers and targeted safety data synthesis, and explicit training signals in SFT and RL for rare failure modes like language mixing and unbounded repetition.

## Evidence and limitations

Results are self-reported experiments on Qwen models with specific benchmarks/datasets (e.g., WildJailbreak, multilingual toxicity corpora); feature coverage is only a representational proxy and does not guarantee downstream behavioral improvement. RL benchmark changes are mixed, with gains mainly limited to reduced repetition; cross-lingual toxicity feature transfer decays with language distance (weaker for Arabic, Chinese, Amharic); the report is dated 2026-04-30, with capabilities per the release version at that time.

[Source](https://qianwen-res.oss-accelerate.aliyuncs.com/qwen-scope/Qwen_Scope.pdf)
