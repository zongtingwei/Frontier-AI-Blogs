# FlashQLA：面向 GDN 的融合线性注意力内核库开源

[阿里 Qwen 博客索引](../../../../indexes/zh/qwen/README.md) · [按年份浏览](../../../../indexes/zh/qwen/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-28

Qwen 官方开源基于 TileLang 的 FlashQLA，针对 Gated Delta Network（GDN）Chunked Prefill 的前向与反向计算做算子融合优化。官方报告在 NVIDIA Hopper 上相比 FLA Triton 内核取得 2-3× 前向加速与 2× 反向加速；利用门控指数衰减实现卡内自动上下文并行（AutoCP），并用 6-8 个 chunk 的 warmup 在部分线性注意力头上替代 M 矩阵校正计算。内核采用 warpgroup specialization，通过共享内存与 mbarrier 在生产者与三个消费者 warpgroup 间重叠数据搬运与 Tensor Core/CUDA Core 计算。

### 用途

可用于加速 Qwen3-Next/Qwen3.5/Qwen3.6 系列 GDN 层的训练与推理，尤其在预训练和边缘侧小模型、长序列、TP 分片场景；仓库提供兼容 FLA 签名的高层 API 及变长序列支持。

### 证据与限制

性能数据为官方在 H200 上、特定头数与序列长度配置下测得，要求 SM90、CUDA 12.8+、PyTorch 2.8+；AutoCP 仅在 batch_size×num_heads≤40 或≤56 且 seq_len≥8192 等条件下启用；warmup 方案基于真实数据中 60-80% 线性注意力头存在门控衰减的观察。

[原文](https://qwen.ai/blog?id=flashqla)
