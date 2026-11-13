---
article_id: 81a665efcb32ae13d41e
source_content_hash: 432a0c479e964be492705c400204b99742895570dd57325538c40cff632cf86d
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: the critic is trained on full states while the actor (or policy) gets
  rendered images as input.
validation: schema, Chinese text, exact source anchor, source version
---

# 用于图像机器人学习的非对称 actor-critic

这篇摘要提出非对称 actor-critic 训练：critic 使用仿真器完整状态，actor 仅接收渲染的 RGBD 图像，以利用仿真中的额外信息训练部分可观测控制策略。研究报告该设计在多种模拟任务上显著改善表现，并结合域随机化开展抓取、推动和移动方块等实体机器人实验；迁移过程中未使用真实世界数据训练。

**阅读价值：**为视觉控制提供训练阶段使用完整状态、部署阶段仅依赖图像的设计参考，可用于规划仿真到现实迁移实验。

**证据与限制：**页面只有摘要，未给出成功率、任务规模或对照细节；未使用真实数据训练不代表所有现实环境均能直接迁移。

[原文](https://openai.com/index/asymmetric-actor-critic-for-image-based-robot-learning)
