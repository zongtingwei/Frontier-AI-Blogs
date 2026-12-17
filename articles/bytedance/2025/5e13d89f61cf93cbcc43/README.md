# SeedEdit 3.0：提升图像编辑一致性与可用率

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-06

博客介绍字节跳动 Seed 团队的 SeedEdit 3.0：基于 Seedream 3.0，结合多源编辑数据、交错训练、专用奖励模型及多种蒸馏与量化加速方法，支持4K图像编辑。团队用数百张真实与合成图像设置23类子任务；官方人工评测中，图像一致性为4.07/5，可用率为56.1%，较SeedEdit 1.6提高17.46%，并报告10秒内推理。博客当时称模型已在即梦网页开放测试、将接入应用，同时承认指令遵循仍需改进。

### 用途

可用于分析高一致性指令图像编辑的数据构造、奖励模型、多阶段训练与推理加速方案，并参考其机器评测和五维人工评测设计。

### 证据与限制

性能领先与可用率均为研发团队在特定测试集和对比模型上的官方报告，未见独立复现；测试样本、评审一致性等细节有限，不能据此推断所有编辑场景的表现。发布时的测试与接入计划不代表当前可用状态。

[原文](https://seed.bytedance.com/en/blog/bytedance-released-image-editing-model-seededit-3-0-enhanced-image-consistency-and-usability-rate)
