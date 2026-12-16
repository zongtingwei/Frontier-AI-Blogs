---
article_id: 93115b27cb252aa5b5e2
source_content_hash: 45bc9e2a4dfb76fa58eb5b18cf0c3d2131549575ca31d4e3f2ad5799076b9283
source_summary_hash: 4295478645b6912b60c9e98e6a0ae41a09b929004e0429fe37ae5d508445726d
generated_at: '2026-12-16T04:24:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: dynamically adjusts sparse attention patterns and computational budget
  in real-time to meet the specific
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:01+00:00'
  input_hash: 1fc364fb2638ca7084bb6c127013a52ac503a175f1b3b4a57a5cdf8c92285e4b
---

# FlexPrefill: A Context-Aware Sparse Attention Mechanism for Efficient Long-Sequence Inference

This is the technical report for FlexPrefill, an ICLR 2025 paper addressing the quadratic growth of attention computation with prompt length during LLM prefill, via a training-free dynamic sparse attention method. It has two components: (1) Query-Aware sparse pattern determination, which estimates attention distributions with block-level pooling and compares Jensen-Shannon divergence against threshold τ (set to 0.1 in experiments) to adaptively choose between Query-Aware mode and fallback to the Vertical-Slash structured mode; (2) cumulative-attention-based index selection, which dynamically selects query-key index blocks per attention head once accumulated attention scores reach threshold γ (0.9 for Yi and Qwen, 0.95 for other models). Implemented with FlashAttention and Triton (block_size=128), it was evaluated on LLaMA-3.1-8B, GLM-4-9B-Chat, Yi-9B-200K, and Qwen2-7B using RULER and InfiniteBench: on RULER, LLaMA averaged 89.18 versus 88.70 for full attention and Qwen 70.75 versus 68.83, while StreamingLLM degraded sharply on long contexts; on InfiniteBench most tasks were close to full attention. Ablations show dynamic budgeting beats fixed budgets, and too-large τ or missing the minimum 1024-token budget hurts performance; an appendix gives a duality argument for the optimality of the cumulative attention objective, and latency tests show a 3.49x speedup for LLaMA at 128k with γ=0.9.

## Practical use

Useful for understanding the design and implementation of a training-free dynamic sparse attention prefill acceleration scheme: the specific JSD pattern-determination algorithm, the effect of γ on the speed-accuracy tradeoff (full data table for γ from 0.6 to 0.97), latency breakdown analysis, and minimum/maximum budget ablations, supporting selection and reproduction for long-context inference optimization.

## Evidence and limitations

Evaluation covers only four 7B-9B models, two benchmarks (RULER and InfiniteBench), and a single A100; throughput speedup figures are the report's own graphics-based numbers. The method only applies to prefill (decoding remains dense); sparse scores are slightly below full attention on some models (e.g., Yi), Qwen's absolute 128k scores remain notably low, and lowering γ speeds up further but degrades performance—tradeoffs reported by the authors themselves.

[Source](https://arxiv.org/pdf/2502.20766)
