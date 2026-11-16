---
article_id: d46d4e6059eb12e4c6ee
source_content_hash: 09d33af9bb03089ba733ed5fd65814c13629fa0a0915a2182dbc9ddbaa59d607
generated_at: '2026-11-16T11:06:09+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 09d33af9bb03089ba733
source_anchor: Gemini Robotics more than doubles performance on a comprehensive generalization
  benchmark compared to other state-of-the-art
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:09+00:00'
  source_content_hash: 09d33af9bb03089ba733ed5fd65814c13629fa0a0915a2182dbc9ddbaa59d607
  reading_scope: full_text
---

# Gemini Robotics 与 Gemini Robotics-ER：将 AI 带入物理世界

博客介绍基于 Gemini 2.0 的两款机器人模型：Gemini Robotics 是视觉-语言-动作（VLA）模型，以物理动作为输出模态直接控制机器人；Gemini Robotics-ER 提供增强的空间理解与具身推理，供机器人研究者接入自己的底层控制器。博客称在综合泛化基准上 Gemini Robotics 的表现超过其他先进 VLA 模型一倍以上，可处理新物体、多样指令和新环境，具备可操控性与精细操作能力（如折纸、装密封袋）；主要在 ALOHA 2 双臂平台上训练，也适配 Franka 双臂与 Apptronik 的 Apollo 人形机器人。Gemini Robotics-ER 在端到端设置中成功率比 Gemini 2.0 高 2-3 倍。

**阅读价值：**了解 VLA 模型的三要素框架（通用性、交互性、灵巧性）、多形态适配方案，以及 Gemini Robotics-ER 如何与底层安全控制器接口；附带可评估具身 AI 语义安全的 ASIMOV 数据集。

**证据与限制：**性能数字来自官方技术报告的自报评测；与 Apptronik、Agile Robots、Boston Dynamics 等为合作与信任测试者关系；博客为发布介绍，未涉及实际部署或商用结果。

[原文](https://deepmind.google/blog/gemini-robotics-brings-ai-into-the-physical-world)
