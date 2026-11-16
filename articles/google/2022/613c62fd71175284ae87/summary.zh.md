---
article_id: 613c62fd71175284ae87
source_content_hash: d8cb68ca33437990071586521865b3fd6e1ce24d03568675f93f81e2a75d4a52
generated_at: '2026-11-16T11:11:54+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d8cb68ca334379900715
source_anchor: can both keep the plasma steady and be used to accurately sculpt it
  into different shapes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:54+00:00'
  source_content_hash: d8cb68ca33437990071586521865b3fd6e1ce24d03568675f93f81e2a75d4a52
  reading_scope: full_text
---

# 深度强化学习控制托卡马克等离子体

DeepMind与EPFL瑞士等离子体中心在模拟环境训练深度强化学习控制器，并在洛桑TCV托卡马克上验证；单个神经网络可同时控制19个磁线圈，使等离子体保持稳定并形成不同形状。系统展示了snowflake、近似ITER及TCV首次实现的双等离子体droplet等形态，改变目标即可自主寻找控制器。博客还补充，2024年发布的开源TORAX以JAX模拟等离子体核心的温度、密度和电流变化，可扩展控制器训练能力。

**阅读价值：**为实验机会稀缺、模拟成本高的复杂物理控制提供训练与实机验证路径，也可参考其单控制器处理多线圈、多形态目标的设计及后续模拟工具。

**证据与限制：**成果是TCV上的等离子体磁控制实验，不代表已实现聚变产能或商业能源；模拟器速度与硬件每日变化仍是限制，关于工业控制和其他领域的广泛前景属于预测。

[原文](https://deepmind.google/blog/accelerating-fusion-science-through-learned-plasma-control)
