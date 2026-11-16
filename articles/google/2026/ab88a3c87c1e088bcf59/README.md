# DiffusionGemma：以文本扩散提升本地生成速度

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-10

博客介绍实验性开放模型 DiffusionGemma：26B MoE 总参数、推理激活 3.8B，采用 Apache 2.0 许可，每次并行生成 256 个 token，并通过迭代修正文本。官方报告其在专用 GPU 上最高提速 4 倍，单张 H100 超过 1000 token/s、RTX 5090 超过 700 token/s；量化后可纳入 18GB 显存。双向注意力适合行内编辑、代码填充等非线性任务，Unsloth 还展示了数独微调示例。

### 用途

可用于评估本地低并发交互、快速迭代和非线性文本生成方案，并参考 MLX、vLLM、Transformers 等部署及微调路径。

### 证据与限制

速度为官方在指定硬件上的报告，整体输出质量低于标准 Gemma 4；高 QPS 云服务中收益递减且成本可能更高，追求最高质量时官方建议采用标准 Gemma 4。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/diffusion-gemma-faster-text-generation)
