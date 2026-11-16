---
article_id: 6e2ed369e6496bb05919
source_content_hash: 8223c93b10432d46d48190185d929265e9f925a2bfac92750af2a5ed757ba901
source_summary_hash: 092c544be338ac2aba6315aa9fab6639cd6ce363d06279c0e5a3bf2515038a4c
generated_at: '2026-11-16T15:49:42+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We release 14 groups of SAEs covering 7 model variants from the
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:40+00:00'
  input_hash: 1e2b1537380eef3f16bdf825100981185e2eb992db9cdde2a65804ec2f8a26b9
---

# Qwen-Scope: Turning Sparse Features into Development Tools for Large Language Models

The Qwen team released the open-source SAE suite Qwen-Scope, covering all transformer layers of 7 Qwen3 and Qwen3.5 model variants (dense and MoE) with 14 groups of SAE weights, expansion factors of 16x or 64x hidden dimension, Top-k of 50 or 100, and auxiliary losses to reduce dead features during training. The report demonstrates four applications: (1) inference-time feature steering, e.g., suppressing Chinese features to fix unintended language mixing in English responses or activating Classical Chinese features for style transfer; (2) evaluation analysis, using feature coverage as an evaluation-free proxy for benchmark redundancy and similarity, with Spearman correlation of ~0.85 against performance-based redundancy across 17 benchmarks; (3) data workflows, where a few SAE features suffice to build a multilingual toxicity classifier (English F1 above 0.90, retaining ~99% performance with only 10% of discovery data), and feature-driven safety data synthesis reaches 99.74% target feature coverage at matched budget, with 4k feature-driven synthetic plus 4k real safety data achieving safety accuracy of 77.75, close to a 120k pure-safety-data setting; (4) post-training optimization, where SASFT suppresses language features via auxiliary loss and reduces code-switching rates by over 50% in most settings on Gemma-2, Llama-3.1, and Qwen3, and SAE-steered synthesis of rare negative samples in RL significantly speeds up repetition-rate reduction on Qwen3-1.7B/8B/30B-A3.

## Practical use

Provides open-source SAE weights and four reusable pipelines for Qwen-model interpretability research and engineering: diagnosing and fixing bad generations, evaluation-free analysis of benchmark redundancy and overlap to slim evaluation suites, low-cost multilingual toxicity classifiers and targeted safety data synthesis, and explicit training signals in SFT and RL for rare failure modes like language mixing and unbounded repetition.

## Evidence and limitations

Results are self-reported experiments on Qwen models with specific benchmarks/datasets (e.g., WildJailbreak, multilingual toxicity corpora); feature coverage is only a representational proxy and does not guarantee downstream behavioral improvement. RL benchmark changes are mixed, with gains mainly limited to reduced repetition; cross-lingual toxicity feature transfer decays with language distance (weaker for Arabic, Chinese, Amharic); the report is dated 2026-04-30, with capabilities per the release version at that time.

[Source](https://qianwen-res.oss-accelerate.aliyuncs.com/qwen-scope/Qwen_Scope.pdf)
