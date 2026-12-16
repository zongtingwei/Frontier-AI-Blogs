---
article_id: d07575a73f837a184fcc
source_content_hash: 2601f2099e98b7997e659acbfd5cad7d701bee009df459eccede125d598370b2
source_summary_hash: bd3038600daf51007f7c01d645c661af2ac84703e49009846fcffbdfe5e16477
generated_at: '2026-12-16T04:24:49+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: stores the low-rank key cache and offloads the value cache to reduce
  the memory
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:26:02+00:00'
  input_hash: 7e0362298e9590df12287bd307bc694a60d2f95823c28c5200153fee19d2cc8c
---

# ShadowKV: KV Cache in Shadows for High-Throughput Long-Context LLM Inference

ShadowKV is a system for high-throughput long-context LLM inference built on two observations: pre-RoPE key caches are extremely low-rank (rank 160 compresses them over 6x without accuracy loss, with the low-rank subspace shared within a sequence and its continuations but not across sequences), and most post-RoPE keys are highly cosine-similar to neighboring tokens, so chunk means can serve as landmarks to select important KV pairs at a 1.56% sparse budget, with 0.2-0.3% outlier chunks kept on GPU. During prefill, the system SVD-compresses pre-RoPE keys to low rank and offloads the value cache to CPU; during decoding it uses landmarks to select chunks, reconstructs key caches online from low-rank projections, and overlaps key reconstruction with value fetching using multiple streams. Evaluations on RULER, LongBench, NIAH, InfiniteBench with Llama-3.1-8B, Llama-3-8B-1M, GLM-4-9B-1M, and Yi-9B-200K report up to 6x larger batch sizes and up to 3.04x throughput on A100 (2.97x for Llama-3-8B-1M, 2.56x for GLM-4-9B-1M, 2.66x for Yi-9B-200K), exceeding a hypothetical unlimited-batch baseline with unlimited GPU memory; the equivalent bandwidth is estimated at ~7.2 TB/s with ~7.08x memory savings. It reportedly beats Quest, Loki, and InfiniGen at the same sparse budget, outperforms SnapKV and StreamingLLM on Multi-NIAH multi-turn dialogue, and retains accuracy under FP8.

## Practical use

Useful for understanding system design for KV cache compression and CPU offloading in long-context inference: low-rank key caching plus value offloading, chunk-landmark sparse selection, outlier retention, temporal-locality caching, and CUDA kernel overlap. Deployment or reproduction can reference its specific hyperparameters (rank 160, chunk size 8, 1.56% sparse budget, 48 outliers) and ablations on outlier count, chunk size, and rank; code is at github.com/ByteDance-Seed/ShadowKV.

## Evidence and limitations

Results are self-reported A100 single-GPU evaluations on 7B-9B models with up to 1M context; the unlimited-batch throughput baseline is derived from theoretical memory bandwidth rather than measured. Accuracy conclusions are limited to the tested benchmarks and models, the low-rank pre-RoPE key assumption needs separate validation for other architectures and hardware, and the report is an arXiv preprint (v3, April 25, 2025), not peer-reviewed.

[Source](https://arxiv.org/pdf/2410.21465)
