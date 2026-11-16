# Seedream 3.0 文生图模型技术报告发布

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-16

字节跳动 Seed 团队于2025年4月发布 Seedream 3.0 技术报告，介绍该高分辨率中英双语文生图模型。技术要点包括缺陷感知数据扩充（有效数据量增加20%以上）、跨模态 RoPE、多分辨率混合训练实现原生2K输出、基于VLM且参数从0.8B扩展到20B以上的奖励模型，以及采样蒸馏使1K图像端到端生成约3秒。在 Artificial Analysis 排名中曾一度位居前列。

### 用途

了解工业级文生图模型在数据策略、文本渲染、原生高分辨率与推理加速上的具体实现，可用于文生图系统研发参考。

### 证据与限制

评测结果（如 Elo、Artificial Analysis 排名截至2025年4月15日）为主观或第三方指标，属当时官方报告，非独立复现验证。

[原文](https://seed.bytedance.com/en/blog/seedream-3-0-text-to-image-model-technical-report-released)
