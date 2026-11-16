---
article_id: 56d2258c52faa83724a3
source_content_hash: f5593479a128e01693129fa04370b3330eb3780713426fd207944b427f2d46f5
generated_at: '2026-11-16T11:30:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f5593479a128e0169312
source_anchor: Instead, we chose broad task learning, training models on a huge number
  of tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:30:32+00:00'
  source_content_hash: f5593479a128e01693129fa04370b3330eb3780713426fd207944b427f2d46f5
  reading_scope: full_text
---

# Gemini Robotics 如何通过广泛任务训练实现机器人操作

博客介绍以机器人专用数据微调 Gemini 2.0 的模型系列，通过广泛任务学习探索泛化能力。基于 Gemini 2.0 Flash 的 Robotics-ER 负责物体识别、空间推理及动作代码生成；Gemini Robotics 将视觉、语言和动作结合，用于交互及灵巧操作。团队报告机器人完成陌生玩具扣篮、餐盒打包和折纸等任务，并介绍其适配 ALOHA、Apollo 等不同机器人形态的能力。

**阅读价值：**可用于理解具身推理与视觉语言动作模型的职责差异，以及广泛任务训练和跨机器人形态适配的开发思路。

**证据与限制：**示例及灵巧性领先表述来自官方，正文未提供成功率、测试规模或对照细节；Robotics-ER 当时面向可信测试者和合作伙伴，家庭应用仍属未来设想。

[原文](https://blog.google/products-and-platforms/products/gemini/how-we-built-gemini-robotics)
