---
article_id: ab95a9724d1ed40d9332
source_content_hash: 894638b5ca0fad070dbc410b17feb825b923389f900bd3348244be9de1b44494
generated_at: '2026-12-15T06:21:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 894638b5ca0fad070dbc
source_anchor: Nano Banana 3 is adapted from Gemini 3.6 Flash. For more information
  about the model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T06:21:38+00:00'
  source_content_hash: 894638b5ca0fad070dbc410b17feb825b923389f900bd3348244be9de1b44494
  reading_scope: full_text
---

# Nano Banana 3 模型卡：多模态图像生成与编辑模型报告

报告介绍 Nano Banana 3，一个隶属 Gemini 3 系列、由 Gemini 3.6 Flash 适配而来的原生多模态模型，支持文本和图像输入，输出图像（4K token）与文本（64K token），图像输入上下文窗口最高 1M token。2026 年 12 月发布的评测显示，与 Nano Banana 2.1 和 GPT-Image-2.5 Sunburst 相比，该模型在多项内部基准上表现领先：世界知识 0.776、文本渲染 0.716、透明度 0.93、Agentic Thinking 0.601、精确编辑 0.824；Elo 类基准上角色一致性 1053、墨迹编辑 1072、分层分解 1109，但风格化（1040）低于 Nano Banana 2.1（1098），颜色控制（1033）低于 GPT-Image-2.5（1146）。评测方法包括 SxS 人工 Elo 评估和单侧 AutoRater。已知限制包括小字号文本渲染模糊、角色一致性不完美、墨迹编辑中指令遵循不完整、罕见主体姿态残留、左右空间定位混淆及世界知识、3D 推理与事实性方面的不足。安全方面，内容安全表现与 Gemini 3 Flash 相似或更优，前沿安全评估基于 Gemini 3.1 Pro 和 3.7 Flash 的结果推断其不会达到任何 T/CCL；输出带 SynthID 水印和 C2PA 内容凭证。知识截止日期为 2026 年 3 月，部分领域可能仅更新至 2025 年 1 月。

**阅读价值：**可用于了解该图像生成与编辑模型的能力范围、分发渠道（Gemini app、AI Studio、Gemini API、Google Workspace 等）、输入输出规格、各基准的具体得分与已知质量缺陷，便于开发者选型、设定提示策略（如避免长段落小字文本）并核查水印与使用政策限制。

**证据与限制：**评测结果为 2026 年 12 月 Google 自报的内部基准，与竞品对比基于其内部方法而非公开第三方复现；文本渲染、事实性等数值为 AutoRater 自动评估；部分能力依赖其他 Gemini 模型（如 Gemini 4 Hydrogen），相关安全评估为间接推断；模型卡可能随版本更新而修改。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-3-Model-Card.pdf)
