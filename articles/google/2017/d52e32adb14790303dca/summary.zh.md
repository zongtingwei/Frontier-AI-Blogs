---
article_id: d52e32adb14790303dca
source_content_hash: 4b923d7c486e212b02a6ec46e973bfab84a74a7494d756a769423c33e078c103
generated_at: '2026-11-16T11:05:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4b923d7c486e212b02a6
source_anchor: we seek ways to produce flexible and natural behaviours that can be
  reused and adapted to solve tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:40+00:00'
  source_content_hash: 4b923d7c486e212b02a6ec46e973bfab84a74a7494d756a769423c33e078c103
  reading_scope: full_text
---

# 在模拟环境中产生灵活的运动行为：三篇论文介绍

博客介绍DeepMind三篇关于模拟身体运动控制的论文：第一篇仅用前进、不摔倒等简单高层目标，让多种模拟身体在复杂地形中从零涌现出跳跃、转身、蹲伏等行为；第二篇用对抗性模仿学习从动作捕捉数据预训练类人技能（行走、起身、跑步），再迁移到爬楼梯、走廊导航等任务；第三篇基于生成模型学习行为间关系，可模仿单个示范动作并产生从未见过的行为切换。

**阅读价值：**展示了减少手工工程、获得可复用运动技能的三条具体技术路线（目标涌现、对抗模仿、生成式行为建模），可作为物理模拟运动控制研究的方法参考。

**证据与限制：**全部结果在物理模拟环境中获得，未涉及真实机器人；博客也指出未来才可能扩展到更复杂情境下的更多行为协调。

[原文](https://deepmind.google/blog/producing-flexible-behaviours-in-simulated-environments)
