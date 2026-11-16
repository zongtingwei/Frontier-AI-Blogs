---
article_id: c7ead31637f05a18d146
source_content_hash: 8bf0294008c87867a45b47177726a2d295ba2a70644c2d6307a2c9bd275e0dae
generated_at: '2026-11-16T08:43:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8bf0294008c87867a45b
source_anchor: trained on **15.6 million samples** with training-time randomization
  over all parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:05+00:00'
  source_content_hash: 8bf0294008c87867a45b47177726a2d295ba2a70644c2d6307a2c9bd275e0dae
  reading_scope: full_text
---

# Qwen-RobotNav：面向智能体导航系统的可配置导航模型

博客介绍 Qwen-RobotNav，一个基于 Qwen3-VL 的导航模型，通过任务模式与四个观测控制轴（视觉 token 预算、时间衰减、相机权重、帧采样模式）实现推理时可配置的上下文策略，训练数据为 1560 万样本并在训练时随机化全部参数。单一权重在 VLN-CE R2R/RxR、HM3Dv2 物体目标导航、EVT-Bench 跟踪、NAVSIM 驾驶与 EQA 五类任务上报告领先结果，如 8B 在 R2R 72.1% SR、RxR 76.5% SR。该模型在两级系统中作为可重配置导航基元，上层规划器通过自然语言下发子目标与调用参数，并以轨迹摘要加证据笔记本维护两级记忆；实机部署于 Unitree Go2 四足机器人（Jetson Thor，196ms 延迟），在未见环境中零-shot 执行指令导航与开放式任务。

**阅读价值：**可用于了解多任务导航的上下文建模思路、把导航模型设计为智能体可调用基元的系统架构，以及训练时随机化配置以实现推理时泛化的做法；评测表可作 VLN、物体导航、跟踪、驾驶与 EQA 方法的对比参考。

**证据与限制：**所有性能数字为博客官方报告的基准评测结果，实机演示仅限四足机器人少量场景且为零-shot 未见环境，不代表其他平台或广泛真实条件；EQA 结果依赖特定上层模型组合；两级记忆与自动化视频合成数据管线的效果未附独立消融细节。

[原文](https://qwen.ai/blog?id=qwen-robotnav)
