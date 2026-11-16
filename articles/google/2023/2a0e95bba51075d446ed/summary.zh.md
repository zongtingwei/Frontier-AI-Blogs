---
article_id: 2a0e95bba51075d446ed
source_content_hash: eeb7274770e8913372a97eebe578bdb9b765ec573c6c8f41c7ed218e2763b2e0
generated_at: '2026-11-16T11:12:05+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: eeb7274770e8913372a9
source_anchor: Together with partners from 33 academic labs we have pooled data from
  22 different robot types
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:05+00:00'
  source_content_hash: eeb7274770e8913372a97eebe578bdb9b765ec573c6c8f41c7ed218e2763b2e0
  reading_scope: full_text
---

# Open X-Embodiment推动跨机器人学习

Google DeepMind与33个学术实验室汇集22种机器人的数据，建立Open X-Embodiment数据集，覆盖500多项技能、15万项任务和逾100万个回合，并训练RT-1-X与RT-2-X。官方报告，RT-1-X在五个实验室、五种常用机器人上的平均成功率较各自专用方法提高50%；RT-2-X在新技能测试中的成功率是RT-2的三倍，并表现出更好的空间关系理解。

**阅读价值：**当时发布的数据集和RT-1-X模型检查点可用于跨本体训练、迁移评测和复现基线，减少单个实验室收集多机器人演示数据的负担。

**证据与限制：**结果来自合作方特定任务和官方评测，50%是平均相对提升，不代表所有环境；跨平台共同训练带来新能力依赖足够高容量架构，博客未证明模型可安全通用部署。

[原文](https://deepmind.google/blog/scaling-up-learning-across-many-different-robot-types)
