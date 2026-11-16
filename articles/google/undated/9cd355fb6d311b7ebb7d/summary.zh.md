---
article_id: 9cd355fb6d311b7ebb7d
source_content_hash: 3ee616ba315e30b16b4e5fe680b3afaa5c272ac161d2bf28bbbf24cb073dde05
generated_at: '2026-11-16T15:47:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3ee616ba315e30b16b4e
source_anchor: specializes in reasoning critical for robotics, including visual, spatial,
  and temporal understanding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:49+00:00'
  source_content_hash: 3ee616ba315e30b16b4e5fe680b3afaa5c272ac161d2bf28bbbf24cb073dde05
  reading_scope: full_text
---

# Gemini Robotics-ER 2 模型卡（技术报告）

报告介绍 Gemini Robotics ER（Embodied Reasoning）2，一个增强空间、时间与物理推理能力的视觉语言模型，基于 Gemini 3.5 Flash 构建，训练时在 Gemini 3.5 训练数据基础上加入了具身推理任务相关数据集。输入支持文本、图像、视频、音频交错，上下文窗口最高 128k，输出为文本，最高 64K token。模型使用 Google TPU 训练，软件栈为 JAX 与 ML Pathways。分发渠道包括 Google AI Studio、Gemini API 及 Gemini Enterprise Agent Platform（private preview）。模型专注机器人相关推理，包括视觉、空间与时间理解、工具编排和物理智能体的成功检测。评测结果与安全评测结果均指向发布帖中的图 1-4 与图 5，报告本身未列出具体数值。

**阅读价值：**可用于快速了解该模型的输入输出规格、架构基础、训练硬件与软件栈、分发渠道，以及机器人场景下的预期用途和禁用范围（如医疗、交通等安全关键场景）。

**证据与限制：**报告未给出具体评测数值与已知局限细节，均需参照发布帖和 Gemini 3.5 Flash 模型卡；使用时须遵守服务条款，且不得用于故障可能导致死亡、人身伤害或财产损失的安全关键应用。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Robotics-ER-2-Model-Card.pdf)
