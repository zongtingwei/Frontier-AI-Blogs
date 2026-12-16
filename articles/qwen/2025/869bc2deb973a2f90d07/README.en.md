# Qwen2.5-1M Technical Report

[Alibaba Qwen reports](../../../../indexes/en/qwen/reports.md) · [Archived PDF](files/9fe4f46a6f9a945499aa702edb26c64daa6da7192f05cb995dc4e03eff6cee83.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-01-26

This technical report introduces the Qwen2.5-1M series with 1M-token context: open-source Qwen2.5-7B-Instruct-1M and Qwen2.5-14B-Instruct-1M (8K generation, Apache 2.0) and the API model Qwen2.5-Turbo (MoE). Training uses synthetic long-range-dependency data (FIM, keyword/position retrieval, paragraph reordering), five-stage progressive context extension (4096 to 262144 tokens with RoPE base frequency raised from 10000 to 10000000), Qwen-Agent-generated long instruction data, two-stage SFT, and offline RL where RL on only short (≤8K) samples yields +0.20 to +0.75 on LongBench-Chat. Inference contributions include training-free length extrapolation (DCA combined with YaRN, extending 256K training length to 1M), MInference-based sparse attention with chunked prefill (32K chunks cut activation memory by 96.7%), sparse-attention configuration refinement, and BladeLLM engine optimizations; the 14B model and Turbo reach 100% accuracy on 1M-context passkey retrieval, Qwen2.5-14B-Instruct-1M scores 92.2 on RULER 128K and beats GPT-4o-mini on several tasks, short-context performance is on par with the 128K version, and sparse attention plus engine optimizations give 3.2x to 6.7x prefill speedup on H20/A100 (e.g., 14B on H20 from 12.2 minutes to 109 seconds).

## Practical use

Offers a complete engineering playbook for long-context model training and deployment, with details and ablations on progressive pretraining, synthetic data design, DCA extrapolation, sparse attention refinement, and inference engine optimization; the inference optimizations are open-sourced and integrated into vLLM, directly reusable for self-hosted Qwen2.5 deployments.

## Evidence and limitations

All performance numbers are self-reported evaluations (RULER, LV-Eval, LongBench-Chat, etc.), and long-context benchmarks cover at most 128K–256K or retrieval-style tasks, which may not reflect real complex tasks; sparse attention accuracy can drop to 60% or lower beyond 400K context before refinement, speed tests used batch size 1 on specific GPUs, Qwen2.5-Turbo was an API service at the time, and open weights exclude 1M versions of larger models like 72B.

[Source](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-1M/Qwen2_5_1M_Technical_Report.pdf)
