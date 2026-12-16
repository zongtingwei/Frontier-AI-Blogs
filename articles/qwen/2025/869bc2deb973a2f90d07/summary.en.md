---
article_id: 869bc2deb973a2f90d07
source_content_hash: ba5e589a2dc8fab07df2b25ce13faeb6389fbed56b05aed6bf55c5670f6bdf29
source_summary_hash: 22f967e8e54d7549f7153c22d2199f2ae6de7a2f2b566c77298918c9eb3e14cf
generated_at: '2026-12-16T04:24:59+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the Qwen2.5-1M models achieve a remarkable 3x to 7x prefill
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T04:25:58+00:00'
  input_hash: 0e88c8ce0bb31d4fbf814b5dc0a80abbf20107778c490c9911f12a47fd12b6d2
---

# Qwen2.5-1M Technical Report

This technical report introduces the Qwen2.5-1M series with 1M-token context: open-source Qwen2.5-7B-Instruct-1M and Qwen2.5-14B-Instruct-1M (8K generation, Apache 2.0) and the API model Qwen2.5-Turbo (MoE). Training uses synthetic long-range-dependency data (FIM, keyword/position retrieval, paragraph reordering), five-stage progressive context extension (4096 to 262144 tokens with RoPE base frequency raised from 10000 to 10000000), Qwen-Agent-generated long instruction data, two-stage SFT, and offline RL where RL on only short (≤8K) samples yields +0.20 to +0.75 on LongBench-Chat. Inference contributions include training-free length extrapolation (DCA combined with YaRN, extending 256K training length to 1M), MInference-based sparse attention with chunked prefill (32K chunks cut activation memory by 96.7%), sparse-attention configuration refinement, and BladeLLM engine optimizations; the 14B model and Turbo reach 100% accuracy on 1M-context passkey retrieval, Qwen2.5-14B-Instruct-1M scores 92.2 on RULER 128K and beats GPT-4o-mini on several tasks, short-context performance is on par with the 128K version, and sparse attention plus engine optimizations give 3.2x to 6.7x prefill speedup on H20/A100 (e.g., 14B on H20 from 12.2 minutes to 109 seconds).

## Practical use

Offers a complete engineering playbook for long-context model training and deployment, with details and ablations on progressive pretraining, synthetic data design, DCA extrapolation, sparse attention refinement, and inference engine optimization; the inference optimizations are open-sourced and integrated into vLLM, directly reusable for self-hosted Qwen2.5 deployments.

## Evidence and limitations

All performance numbers are self-reported evaluations (RULER, LV-Eval, LongBench-Chat, etc.), and long-context benchmarks cover at most 128K–256K or retrieval-style tasks, which may not reflect real complex tasks; sparse attention accuracy can drop to 60% or lower beyond 400K context before refinement, speed tests used batch size 1 on specific GPUs, Qwen2.5-Turbo was an API service at the time, and open weights exclude 1M versions of larger models like 72B.

[Source](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-1M/Qwen2_5_1M_Technical_Report.pdf)
