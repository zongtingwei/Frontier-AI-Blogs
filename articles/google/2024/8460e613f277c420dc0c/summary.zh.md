---
article_id: 8460e613f277c420dc0c
source_content_hash: b4a7275b868e041feafb0446da15105808f0878a222d79b84e0ebc67fda9f898
generated_at: '2026-11-16T15:43:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b4a7275b868e041feafb
source_anchor: Our approach outperforms policies learned from demonstrations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:40+00:00'
  source_content_hash: b4a7275b868e041feafb0446da15105808f0878a222d79b84e0ebc67fda9f898
  reading_scope: full_text
---

# DemoStart：面向多指灵巧手 sim-to-real 的演示引导自动课程强化学习技术报告

报告提出 DemoStart，一种自动课程强化学习方法：先用少量仿真演示生成不同难度的起始状态（任务参数），配合零方差过滤（ZVF，只训练有时成功有时失败的起始状态）和偏向演示前段状态的机制，在稀疏奖励下用 MPO 训练特权观测的教师策略；再通过行为克隆蒸馏为仅用 RGB 图像和本体感觉的学生策略，结合域随机化和照片级渲染实现零-shot sim-to-real 迁移。实验使用 Kuka LBR iiwa 14 机械臂加三指 DEX-EE Hand（12 自由度），动作空间为 18 维。仿真中五个任务（插头提起、插头插入、方块翻转、螺母拧螺栓、螺丝刀入杯）成功率均超过 98%；真机迁移中插头提起 97%、方块翻转 97%、插头插入 64%，优于 SAC-X 蒸馏和真机遥操作演示行为克隆基线（插入分别仅 1% 和 2%）。相比直接从演示学习，所需演示数量减少两个数量级（仿真中 20 条演示相当于半小时采集，真机基线 2753 条相当于 27 小时）。

**阅读价值：**可用于了解如何在演示极少、仅有稀疏二值奖励的条件下训练高自由度灵巧操作策略并零-shot 迁移到真机；报告的三机制设计、消融实验（相机数量、照片级渲染、观测表示对真机性能的影响）和失败模式分析对设计 sim-to-real 流水线和演示采集方案有直接参考价值。

**证据与限制：**结果基于报告中的特定机器人平台（Kuka iiwa 14 + DEX-EE 三指手）和五个任务，任务对象位置部分固定，泛化能力未系统评估；插头插入零-shot 迁移成功率仅 64%，且真机求解耗时明显长于仿真；ZVF 在环境随机性高时可能误判有价值的起始状态；ZVF 丢弃大量数据且使用稀疏奖励，方法计算开销高于使用稠密奖励的方法；成功率为报告自报的评测数值，真机各任务仅评测 100 个 episode。

[原文](https://arxiv.org/pdf/2409.06613)
