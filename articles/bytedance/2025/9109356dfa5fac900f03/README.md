# Seedream 3.0 文生图技术报告：数据、训练与推理加速

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-04-16

技术报告介绍中英双语文生图模型 Seedream 3.0：缺陷感知数据保留配合潜空间掩码使有效数据量增加逾20%，视觉—语义联合采样改善分布；跨模态 RoPE、多分辨率混合训练、流匹配与 REPA 支持原生2K输出。后训练采用多粒度美学描述和参数超过20B的 VLM 奖励模型，推理以一致噪声预测、重要时间步采样和量化加速。官方报告其1K图像端到端生成约3秒，并曾在 Artificial Analysis 排名中居首。

### 用途

为文生图系统的数据清洗、高分辨率训练、文字渲染、RLHF 奖励建模和采样蒸馏提供完整工程流程参考。

### 证据与限制

性能、加速及“无损”等结论均为团队报告；榜单截图截至4月15日下午，主观与客观评测不能证明所有场景优势，正文也未给出3秒测试的完整硬件条件。

[原文](https://seed.bytedance.com/en/blog/seedream-3-0-text-to-image-model-technical-report-released)
