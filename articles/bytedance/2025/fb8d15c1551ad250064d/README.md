# Seedance 1.0 视频生成模型技术报告

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-11

Seedance 1.0 技术报告介绍统一文生视频、图生视频模型，可生成1080p、10秒内2—3镜头切换视频。其方法包括精确视频描述、解耦时空层扩散 Transformer、多镜头 MM-RoPE、统一任务训练，以及三类奖励模型和视频专用 RLHF；TSCD、蒸馏与系统优化使 NVIDIA-L20 上以41.4秒生成5秒1080p视频。Artificial Analysis 当时将 T2V、I2V 均列第一，团队另以各300条提示开展人工评测。

### 用途

可用于参考多镜头视频的数据清洗与描述、统一 T2I/T2V/I2V 建模、复合奖励后训练及低 NFE 推理加速，并按硬件条件理解高清视频生成的延迟。

### 证据与限制

41.4秒仅是 NVIDIA-L20 上的团队测试，不能推广到其他硬件或负载。第三方榜首是当时榜单结果；300提示人工评测及维度表现主要由团队组织，正文图片未给出完整分数。报告称加速近无损，但未提供所有场景的独立质量验证。

[原文](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
