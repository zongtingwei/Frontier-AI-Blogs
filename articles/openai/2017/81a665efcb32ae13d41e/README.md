# 用于图像机器人学习的非对称 actor-critic

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-10-18

这篇摘要提出非对称 actor-critic 训练：critic 使用仿真器完整状态，actor 仅接收渲染的 RGBD 图像，以利用仿真中的额外信息训练部分可观测控制策略。研究报告该设计在多种模拟任务上显著改善表现，并结合域随机化开展抓取、推动和移动方块等实体机器人实验；迁移过程中未使用真实世界数据训练。

### 用途

为视觉控制提供训练阶段使用完整状态、部署阶段仅依赖图像的设计参考，可用于规划仿真到现实迁移实验。

### 证据与限制

页面只有摘要，未给出成功率、任务规模或对照细节；未使用真实数据训练不代表所有现实环境均能直接迁移。

[原文](https://openai.com/index/asymmetric-actor-critic-for-image-based-robot-learning)
