# Qwen2.5-1M 技术报告：百万 token 上下文模型与推理框架

[阿里 Qwen 报告目录](../../../../indexes/zh/qwen/reports.md) · [原始 PDF](files/9fe4f46a6f9a945499aa702edb26c64daa6da7192f05cb995dc4e03eff6cee83.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2025-01-26

报告介绍将上下文扩展至 100 万 token 的 Qwen2.5-1M 系列，包括开源的 Qwen2.5-7B-Instruct-1M 与 Qwen2.5-14B-Instruct-1M（生成长度 8K，Apache 2.0 许可）及 API 模型 Qwen2.5-Turbo（MoE）。训练方面采用长程依赖合成数据（FIM、关键词/位置检索、段落重排）、五阶段渐进式上下文扩展（4096→32768→65536→131072→262144 token，RoPE 基频从 10000 提升至 10000000）、基于 Qwen-Agent 生成的长指令数据、两阶段 SFT 与离线 RL（仅用 8K 以内短样本的 RL 在 LongBench-Chat 上带来 +0.20 至 +0.75 的提升）。推理方面提出免训练长度外推（DCA 结合 YaRN 注意力缩放，可将 256K 训练长度扩展至 1M）、基于 MInference 的稀疏注意力并集成 chunked prefill（32K chunk 降低激活显存 96.7%）与稀疏化配置精化，以及 BladeLLM 引擎的内核、动态 chunked 流水线并行和全异步调度优化。结果显示模型在 1M 上下文 Passkey 检索中 14B 与 Turbo 达到 100% 准确率，Qwen2.5-14B-Instruct-1M 在 RULER 128K 上取得 92.2 分并多项超越 GPT-4o-mini，短文本任务性能与 128K 版本基本持平；稀疏注意力与引擎优化在 H20/A100 上实现 1M 上下文 prefill 3.2 至 6.7 倍加速，例如 14B 模型在 H20 上从 12.2 分钟降至 109 秒。

### 用途

可用于了解长上下文模型训练与部署的完整工程方案：渐进式预训练策略、合成数据任务设计、DCA 长度外推、稀疏注意力精化及推理引擎优化均有细节和消融数据，其中推理框架优化已开源并集成进 vLLM，可直接复用于 Qwen2.5 系列的自托管部署。

### 证据与限制

所有性能数字为报告自报的评测结果（RULER、LV-Eval、LongBench-Chat 等），长上下文基准最长仅覆盖 128K–256K 或检索类任务，不能等同于真实复杂任务表现；稀疏注意力在超过 400K 上下文时未精化前准确率可降至 60% 或更低，速度测试为 batch size 1、特定 GPU 配置下的结果；Qwen2.5-Turbo 为当时 API 服务，开源权重不含 72B 等更大模型的 1M 版本。

[原文](https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen2.5-1M/Qwen2_5_1M_Technical_Report.pdf)
