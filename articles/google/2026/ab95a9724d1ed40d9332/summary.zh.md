---
article_id: ab95a9724d1ed40d9332
source_content_hash: d8e8204ea481e32f236aeb8a46506e31866706cf5e5acaa92aacaf46649b1380
generated_at: '2026-12-09T01:06:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d8e8204ea481e32f236a
source_anchor: Nano Banana 3 is adapted from Gemini 3.6 Flash. For more information
  about the model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:06:58+00:00'
  source_content_hash: d8e8204ea481e32f236aeb8a46506e31866706cf5e5acaa92aacaf46649b1380
  reading_scope: full_text
---

# Nano Banana 3 模型卡：Gemini 3 系列图像生成与编辑模型报告

报告介绍 Nano Banana 3，为 Gemini 3 系列的原生多模态模型，由 Gemini 3.6 Flash 适配而来，部分扩展能力依赖其他 Gemini 模型（如 Gemini 4 Hydrogen）。输入支持 64K token 文本与图像（总上下文窗口最高 1M token），输出为图像（4K token）与文本（64K token）。模型经 Gemini app、Google AI Studio、Gemini API、Google Search、Workspace 等渠道分发。评测采用内部能力集（T2I 覆盖文本渲染、事实性、字体与颜色控制等；编辑覆盖风格化、角色一致性、墨迹编辑、产品重上下文化等）加回归集，方法包括 SxS 人工评估取 Elo 和单侧 AutoRater。截至 2026 年 12 月的结果显示：世界知识 0.776、文本渲染 0.716、透明度 0.93、Agentic Thinking 0.601、精确编辑 0.824，Layer Decomposition Elo 1109±24；多数指标优于 Nano Banana 2.1 和 GPT-Image-2.5 Sunburst，但颜色控制（1033 vs 1146）与风格化（1040 vs 1098）低于对比对象或前代。已知局限包括小字号文本渲染差、角色一致性不完美、墨迹编辑的指令遵循与墨迹持久性问题、罕见出现编辑时输入图主体姿态持久保留、偶发的空间定位（左右等）混淆、世界知识与 3D 推理受限，以及可能偶发缓慢或超时。安全方面，人工红队评估显示内容安全表现与 Gemini 3 Flash 相当或更好；前沿安全评估基于 Gemini 3.1 Pro 与 3.7 Flash 判断其不太可能达到 T/CCL 级别。缓解措施包括合成描述、生产过滤器及 SynthID 水印与 C2PA 内容凭证。

**阅读价值：**用于了解该图像生成模型的输入输出规格、分发渠道、基准测试口径与量化结果，以及官方声明的具体质量短板（小字渲染、角色一致性、空间定位等）和安全评估结论，便于选型对比与风险预期管理。

**证据与限制：**结果为 2026 年 12 月官方自报的内部评测与 Elo 数据，部分基准为内部 eval，无第三方复核；前沿安全结论系基于其他 Gemini 模型评测的推断而非直接测量；知识截止日期为 2026 年 3 月（部分领域可能限于 2025 年 1 月）；模型卡可能随模型更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-3-Model-Card.pdf)
