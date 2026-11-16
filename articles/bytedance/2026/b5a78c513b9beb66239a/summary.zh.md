---
article_id: b5a78c513b9beb66239a
source_content_hash: 6ca04256a29affe9231eef68bf47370d6d0b00e6b0c723db340b93948b6c1751
generated_at: '2026-11-16T07:18:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6ca04256a29affe9231e
source_anchor: we find that the overall agent performance in "environment learning"
  closely follows a log-sigmoid curve
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:18:48+00:00'
  source_content_hash: 6ca04256a29affe9231eef68bf47370d6d0b00e6b0c723db340b93948b6c1751
  reading_scope: full_text
---

# EdgeBench：测量真实环境学习的超长时程基准与扩展规律

博客介绍 ByteDance Seed 发布的 EdgeBench，一个面向真实环境学习的超长时程基准，包含134个任务、覆盖六个能力领域，每个任务支持至少12小时连续交互。基于约38,000小时交互，官方报告智能体环境学习性能总体符合 log-sigmoid 曲线（平均 R² = 0.998），且各代前沿模型的学习速度约每三个月翻倍。当时已开源51个任务及完整评测框架。

**阅读价值：**可用于了解如何评测智能体从环境反馈中持续学习的能力，以及环境学习速度随模型代际演进的趋势；开源任务与评测框架可供复现和开展相关研究。

**证据与限制：**学习速度结论基于2025年9月至2026年5月间发布的模型、在18个初始表现相近任务上的2小时评测，属于厂商自报的拟合结果；log-sigmoid 拟合反映的是聚合平均轨迹，单任务曲线差异较大，结论不能直接推广到所有任务或模型。

[原文](https://seed.bytedance.com/en/blog/edgebench-measuring-real-world-environment-learning-and-discovering-a-new-scaling-law)
