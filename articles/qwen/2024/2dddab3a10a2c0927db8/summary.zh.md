---
article_id: 2dddab3a10a2c0927db8
source_content_hash: 7991cfb85d5fc59f1c5df077593238bcc997fee2d9f75a432cc7f5f5048bfc90
generated_at: '2026-11-16T13:02:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7991cfb85d5fc59f1c5d
source_anchor: QVQ represents a significant leap forward in AI’s capacity for visual
  understanding and complex problem-solving
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:02:07+00:00'
  source_content_hash: 7991cfb85d5fc59f1c5df077593238bcc997fee2d9f75a432cc7f5f5048bfc90
  reading_scope: full_text
---

# QVQ：面向视觉推理的开放权重模型

博客介绍基于 Qwen2-VL-72B 构建的 QVQ-72B-Preview，用于多模态视觉推理。官方报告其在 MMMU 上获得70.3分，并在 MathVista、MathVision 和 OlympiadBench 等数学科学基准上显示出较强表现，部分缩小与 o1 的差距；示例展示了模型结合图像信息逐步解决数学题。

**阅读价值：**可用于研究图像理解、数学图表推理和多模态问答，也可作为视觉推理模型评测与演示的参考。

**证据与限制：**这是实验性预览模型，可能出现语言混用、递归推理、冗长无结论和安全风险；多步视觉推理中可能逐渐偏离图像内容并产生幻觉，且不能完全替代 Qwen2-VL-72B-Instruct。

[原文](https://qwenlm.github.io/blog/qvq-72b-preview)
