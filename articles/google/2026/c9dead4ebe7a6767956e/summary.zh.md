---
article_id: c9dead4ebe7a6767956e
source_content_hash: e545012ae3494b8410b969a7b93d4b9aaacef64614e0964b57d47f923a9000eb
generated_at: '2026-11-16T15:47:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e545012ae3494b8410b9
source_anchor: Gemini Robotics On-Device is a state-of-the-art Vision-Language-Action
  (VLA) model based on
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:30+00:00'
  source_content_hash: e545012ae3494b8410b969a7b93d4b9aaacef64614e0964b57d47f923a9000eb
  reading_scope: full_text
---

# Gemini Robotics On-Device 2 模型报告：端侧 VLA 机器人操作模型

报告介绍 Gemini Robotics On-Device 2，一个基于 Gemma 端侧模型和 Gemini Robotics 1.5 技术的视觉-语言-动作（VLA）模型，用于通用机器人操作，可在本地设备上高效推理。输入为文本、图像和机器人本体感知数值，输出为机器人动作数值。训练数据包含图像、文本和机器人传感器与动作数据，经去重、安全过滤和质量过滤处理，使用 TPU、JAX 和 ML Pathways 训练，仅向 Trusted Testers 分发。评测覆盖仿真和真机基准，考察场景、指令和动作泛化及分布外指令遵循。报告称在多种机器人本体上相比 On-Device 1 有显著性能提升，对仅在后期训练中引入的新平台学习更快且最终成功率明显更高。模型在域内任务上可与更大模型（如 Gemini Robotics VLA）取得接近结果，适合双臂机器人。已知限制包括对分布外任务泛化能力不足，以及难以控制高自由度机器人。

**阅读价值：**帮助机器人开发者和测试者了解该端侧 VLA 模型的架构、输入输出格式、训练与评测设置、适用场景（双臂站立操作任务）及已知限制，用于评估是否在本地设备部署该模型及设计分层安全方案（语义安全、底层控制器与硬件安全机制）。

**证据与限制：**报告仅概要描述评测方法，数据缩放对比以图表呈现但未给出具体数值；结果主要基于站立双臂操作任务评测，移动平台和全身控制相关风险不在当前评估范围；模型仅向 Trusted Testers 提供，安全评测包括碰撞率、运动质量等指标但未列出具体数据。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-2-Model-Card.pdf)
