# 字节跳动 Seed 团队公开发布 Seedance 1.0 视频生成技术报告

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-11

博客介绍字节跳动 Seed 团队发布的视频生成基础模型 Seedance 1.0 及其技术报告。该模型支持文生视频与图生视频，可在10秒视频中生成2-3次原生多镜头切换，并官方报告在 NVIDIA-L20 上约41.4秒生成5秒1080p视频。技术要点包括精确 caption 模型、解耦时空层的 DiT 架构、多镜头 MM-RoPE、三类奖励模型驱动的 RLHF，以及 TSCD 蒸馏与系统级推理加速。

### 用途

可了解视频生成模型在数据清洗、多镜头叙事建模、奖励模型设计与推理加速方面的完整技术路线，报告中详细描述各模块的具体做法，适合视频生成方向的工程与研究人员参考。

### 证据与限制

评测数据（含 Artificial Analysis 第三方榜单排名和官方300条 prompt 人工评测）来自发布方自报及第三方平台，属2025年6月发布时点的结果；官方提及 Veo 3 Preview 评测时被去除音频，跨模型比较条件需注意。

[原文](https://seed.bytedance.com/en/blog/tech-report-of-seedance-1-0-is-now-publicly-available)
