---
article_id: 4bece2c969edcdfc2e8d
source_content_hash: efbbd85ac1c2b77057dd64c4ad3d6ba0e38ce20705745b3f725bd25219b404f7
generated_at: '2026-11-16T12:47:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: efbbd85ac1c2b77057dd
source_anchor: Qwen2.5-VL can comprehend videos of over 1 hour
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:12+00:00'
  source_content_hash: efbbd85ac1c2b77057dd64c4ad3d6ba0e38ce20705745b3f725bd25219b404f7
  reading_scope: full_text
---

# Qwen2.5-VL：旗舰视觉语言模型发布

博客介绍 Qwen 系列新旗舰视觉语言模型 Qwen2.5-VL，提供 3B、7B、72B 三个规格的开源基座与指令模型。主要能力包括图像物体与地标识别、边界框与点的精确定位（JSON 输出）、多语言多方向 OCR、基于 QwenVL HTML 格式的文档解析、超过 1 小时长视频理解与秒级事件定位，以及可作为视觉 Agent 操作电脑和手机。官方评测称 72B 版在文档与图表理解方面优势明显，7B 版在多项任务上超过 GPT-4o-mini。

**阅读价值：**可了解该模型的六大能力分类、架构更新（动态分辨率、绝对时间编码、Window Attention 视觉编码器）及各规格模型在不同基准上的定位，用于选择视觉理解或 Agent 场景的模型。

**证据与限制：**基准对比为官方自报图示，未列出具体分数；Agent 与视频演示为官方示例，实际效果因任务而异。

[原文](https://qwenlm.github.io/blog/qwen2.5-vl)
