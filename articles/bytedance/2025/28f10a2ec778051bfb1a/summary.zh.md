---
article_id: 28f10a2ec778051bfb1a
source_content_hash: d6d86029f4b6da0932326ce367958958187e48042561b206e4182712b63ebe1d
generated_at: '2026-11-16T08:44:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d6d86029f4b6da093232
source_anchor: achieving state-of-the-art (SOTA) performance on 38 out of 60
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:04+00:00'
  source_content_hash: d6d86029f4b6da0932326ce367958958187e48042561b206e4182712b63ebe1d
  reading_scope: full_text
---

# Seed1.5-VL 技术报告发布：图像、视频、GUI 与游戏的多模态解决方案

博客介绍字节跳动 Seed 团队发布的 Seed1.5-VL，由 532M 参数的 SeedViT、MLP 适配器和 20B 激活参数的 MoE 语言模型组成，预训练使用超过 3T 多模态数据 token。官方报告其在 60 个公开基准中的 38 个达到 SOTA，视频理解 19 个基准中 14 个 SOTA，GUI 智能体任务 7 个中 3 个 SOTA。技术报告详述三阶段预训练、结合拒绝采样与强化学习的后训练，以及多模态并行框架等基础设施设计。

**阅读价值：**了解 VLM 的数据构建、分阶段训练流程、混合奖励强化学习和针对视觉编码器与语言模型负载不均衡的并行训练方案；文中 API、GitHub 示例代码和技术报告链接可用于复现或应用。

**证据与限制：**性能数据为官方自报基准评测结果，模型在细粒度感知（计数、找差异、空间关系）、复杂推理和视频事件时序推断上仍存在局限；文中能力示例为官方演示，实际效果需自行验证。

[原文](https://seed.bytedance.com/en/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)
