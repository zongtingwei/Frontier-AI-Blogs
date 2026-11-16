---
article_id: 6eda7041091c3fd53265
source_content_hash: 318005edf39a6c2b0b85ee6efa7b2030bd245b66145fc8713b6fea8c86e45dd3
generated_at: '2026-11-16T15:43:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 318005edf39a6c2b0b85
source_anchor: a visual goal-conditioned decision transformer capable of consuming
  action-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:46+00:00'
  source_content_hash: 318005edf39a6c2b0b85ee6efa7b2030bd245b66145fc8713b6fea8c86e45dd3
  reading_scope: full_text
---

# RoboCat：多本体多任务机器人操作通用智能体技术报告

报告介绍 RoboCat，一个基于 Gato 架构、使用预训练冻结 VQ-GAN 编码器的视觉目标条件 transformer 决策模型，主模型为 1.18B 参数。它以目标图像指定任务，在 2 个仿真和 3 个真实机器人本体（Sawyer、Panda、KUKA 14-DoF）上共训练 240 个任务、微调 13 个任务，任务包括堆叠、塔/金字塔搭建、抓取、齿轮与水果插入/移除等，使用 36 台真实机器人。模型可在仅 100–1000 条示教数据下微调适应新任务、新物体和新本体，例如微调 500 条示教后真实 Panda 水果入碗插入成功率约 84%，KUKA 大齿轮抓取从 56%（500 条）提升到 86%（1000 条）。报告还展示自改进循环：微调后的智能体自主生成大量数据（配合奖励模型检测成功与策略池自动重置），加入下一轮训练后整体性能与适应效率提升，并观察到跨任务正向迁移；与 59 个视觉基础模型单任务基线相比，RoboCat 在多数训练和少样本微调任务上明显更优。

**阅读价值：**了解多本体通用机器人策略的训练配方：视觉目标条件与 hindsight goal 重标注、VQ-GAN 分词与未来图像 token 预测的作用、少样本微调流程及自主数据采集的成功检测与策略池重置方案，可用于设计多任务机器人学习系统和少示教新技能引入流程。

**证据与限制：**实验限于受控实验室环境，背景视觉多样性低；模型仅用行为克隆，未结合在线强化学习；任务成功多由人工目视统计，奖励模型准确率约 90% 仅用于数据收集与重置；仿真与真实环境未做系统对齐，零样本对新本体（KUKA）成功率为 0，需微调才能工作。报告称模型仅供研究用途，未部署于生产场景。

[原文](https://arxiv.org/pdf/2306.11706)
