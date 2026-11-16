---
article_id: 2c308d1299a47f0fd6c1
source_content_hash: 69f8b43e3681f1c7aba446329d24be25dc0d66590352ced7705a8e64f656c213
generated_at: '2026-11-16T12:47:02+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 69f8b43e3681f1c7aba4
source_anchor: a 20B MMDiT image foundation model that achieves significant advances
  in complex text rendering and precise image editing
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:01+00:00'
  source_content_hash: 69f8b43e3681f1c7aba446329d24be25dc0d66590352ced7705a8e64f656c213
  reading_scope: full_text
---

# Qwen-Image：20B 图像基础模型与原生文本渲染

博客发布 Qwen-Image，一个 20B 参数的 MMDiT 图像基础模型，主打复杂文本渲染与精确图像编辑。官方报告称其在 GenEval、DPG、OneIG-Bench、GEdit、ImgEdit 等公开基准上达到当时的最优水平，并在 LongText-Bench、ChineseWord、TextCraft 上显示尤其中文文本渲染明显优于现有模型。文中展示对联、英文书名、小型手写文字、中英双语长段落及海报、PPT 页面等生成示例。

**阅读价值：**可用于了解 MMDiT 图像模型在多行、段落级及中文等表意文字渲染上的能力表现，以及风格迁移、文字编辑、物体增减等编辑功能的适用范围；可通过 Qwen Chat 的 Image Generation 试用。

**证据与限制：**性能数据为官方自报的基准评测结果，编辑与生成能力细节留待后续技术报告，博客中的示例图仅为定性展示。

[原文](https://qwenlm.github.io/blog/qwen-image)
