# FlexPrefill: A Context-Aware Sparse Attention Mechanism for Efficient Long-Sequence Inference

[ByteDance Seed reports](../../../../indexes/en/bytedance/reports.md) · [Archived PDF](files/d2240298d13ad238d6a0f8c9332dc65321cbcd269f9cca2ebb32d1858063ffe2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-02-28

This is the technical report for FlexPrefill, an ICLR 2025 paper addressing the quadratic growth of attention computation with prompt length during LLM prefill, via a training-free dynamic sparse attention method. It has two components: (1) Query-Aware sparse pattern determination, which estimates attention distributions with block-level pooling and compares Jensen-Shannon divergence against threshold τ (set to 0.1 in experiments) to adaptively choose between Query-Aware mode and fallback to the Vertical-Slash structured mode; (2) cumulative-attention-based index selection, which dynamically selects query-key index blocks per attention head once accumulated attention scores reach threshold γ (0.9 for Yi and Qwen, 0.95 for other models). Implemented with FlashAttention and Triton (block_size=128), it was evaluated on LLaMA-3.1-8B, GLM-4-9B-Chat, Yi-9B-200K, and Qwen2-7B using RULER and InfiniteBench: on RULER, LLaMA averaged 89.18 versus 88.70 for full attention and Qwen 70.75 versus 68.83, while StreamingLLM degraded sharply on long contexts; on InfiniteBench most tasks were close to full attention. Ablations show dynamic budgeting beats fixed budgets, and too-large τ or missing the minimum 1024-token budget hurts performance; an appendix gives a duality argument for the optimality of the cumulative attention objective, and latency tests show a 3.49x speedup for LLaMA at 128k with γ=0.9.

## Practical use

Useful for understanding the design and implementation of a training-free dynamic sparse attention prefill acceleration scheme: the specific JSD pattern-determination algorithm, the effect of γ on the speed-accuracy tradeoff (full data table for γ from 0.6 to 0.97), latency breakdown analysis, and minimum/maximum budget ablations, supporting selection and reproduction for long-context inference optimization.

## Evidence and limitations

Evaluation covers only four 7B-9B models, two benchmarks (RULER and InfiniteBench), and a single A100; throughput speedup figures are the report's own graphics-based numbers. The method only applies to prefill (decoding remains dense); sparse scores are slightly below full attention on some models (e.g., Yi), Qwen's absolute 128k scores remain notably low, and lowering γ speeds up further but degrades performance—tradeoffs reported by the authors themselves.

[Source](https://arxiv.org/pdf/2502.20766)
