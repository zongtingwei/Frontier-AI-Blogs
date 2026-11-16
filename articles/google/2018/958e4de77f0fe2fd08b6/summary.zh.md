---
article_id: 958e4de77f0fe2fd08b6
source_content_hash: 63529afce5de6f7fc0068566110ec1e7df0e7794685dd7a2a968054d03e22500
generated_at: '2026-11-16T11:06:20+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 63529afce5de6f7fc006
source_anchor: delivering consistent energy savings of around 30 percent on average
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:20+00:00'
  source_content_hash: 63529afce5de6f7fc0068566110ec1e7df0e7794685dd7a2a968054d03e22500
  reading_scope: full_text
---

# 安全优先的AI数据中心制冷自主控制

博客介绍DeepMind与Google将此前的AI制冷推荐系统升级为直接控制系统：云上AI每五分钟读取数千个传感器快照，用深度神经网络预测不同动作组合对能耗的影响，在安全约束下选出节能动作并经本地控制系统二次验证后执行。官方报告该系统在多个Google数据中心运行数月后平均节能约30%，性能在九个月内从12%提升至约30%。

**阅读价值：**了解工业场景中AI直接控制系统的安全设计，包括不确定性估计、双层验证和随时退出AI控制模式等八种机制，可作类似控制的参考案例。

**证据与限制：**节能数据为Google当时的官方报告，系统优化边界被刻意收窄以保安全；结果限于数据中心制冷场景，博客未给出其他工业环境的验证。

[原文](https://deepmind.google/blog/safety-first-ai-for-autonomous-data-centre-cooling-and-industrial-control)
