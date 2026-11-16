---
article_id: 3fcda7b32d020af07756
source_content_hash: 929f29aa53d9465e3b99090f86c49f1b83250eba7bd5c007487c62803a8a679b
generated_at: '2026-11-16T15:49:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 929f29aa53d9465e3b99
source_anchor: performed similarly with our flagship Gemini Robotics model on both
  generalization and instruction following performance while running entirely locally
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:04+00:00'
  source_content_hash: 929f29aa53d9465e3b99090f86c49f1b83250eba7bd5c007487c62803a8a679b
  reading_scope: full_text
---

# Gemini Robotics On-Device 模型卡：端侧机器人 VLA 模型

报告介绍 Gemini Robotics On-Device，一个基于 Gemma 端侧模型的视觉-语言-动作（VLA）模型，面向通用机器人操作，可在本地设备高效运行，支持多种任务、场景和机器人类型，当时面向部分受信任测试者开放。输入为文本、图像和机器人本体感知数值，输出为机器人动作数值。模型基于 Gemini Robotics 技术构建，训练数据包含图像、文本和机器人传感器与动作数据，经过去重、安全过滤和质量过滤等处理，训练使用 Google TPU、JAX 与 ML Pathways。评测沿用 Gemini Robotics Benchmark，评估场景、指令和动作泛化及训练分布外任务的指令跟随能力。结果显示其在完全本地运行下与旗舰 Gemini Robotics 模型表现相近；在少于100个样本的七项不同难度灵巧操作任务微调中，超过当时最佳的端侧 VLA 模型。报告还讨论错误与不对齐、偏见、滥用等安全风险，建议结合 Embodied Reasoning 模型与硬件级低层安全控制器形成分层安全方案，并由内部责任与安全委员会（RSC）审查。

**阅读价值：**帮助机器人开发者和安全评审者了解该端侧 VLA 模型的输入输出接口、训练与评测设置、与旗舰模型的性能对比及微调所需样本量（少于100例），并参考其分层安全架构设计。

**证据与限制：**报告自述结果来自 Google DeepMind 内部评测和基准测试，模型当时仅向部分受信任测试者提供；微调对比结论基于七项任务、少于100样本的设置，泛化到其他任务或硬件需另行验证；模型卡可能随版本更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-On-Device-Model-Card.pdf)
