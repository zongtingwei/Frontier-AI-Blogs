---
article_id: 2783cdecc00d8c4482eb
source_content_hash: 0bface9f189a470128ad3dcc04038b8017618d702b813a5657ff462b2808f3ca
generated_at: '2026-11-16T15:49:27+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0bface9f189a470128ad
source_anchor: Nano Banana 2.1 is based on Gemini 3.6 Flash.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:27+00:00'
  source_content_hash: 0bface9f189a470128ad3dcc04038b8017618d702b813a5657ff462b2808f3ca
  reading_scope: full_text
---

# Nano Banana 2.1 模型卡：Gemini 3 系列图像生成与编辑模型

该报告介绍 Nano Banana 2.1，一个属于 Gemini 3 系列的图像生成与编辑模型，基于 Gemini 3.6 Flash 构建，支持文本与图像输入（上下文窗口最高 1M token），输出图像（4K token）与文本（64K token），通过 Gemini App、Google AI Studio、Gemini API、Google Search AI Mode、Google Ads、Google Flow、Google Stitch 等渠道分发。评测覆盖文生图（T2I）、编辑（含角色/产品一致性、涂墨编辑、多图编辑）和多轮对话，采用 SxS 人工对比得出 Elo 分数，事实性用单侧 AutoRater 评估。2026 年 10 月结果显示，Thinking 版本总体偏好 Elo 为 1050±14，编辑类基准普遍高于对比模型；信息图事实性得分 0.521。报告同时列出已知限制，并说明人工红队与前沿安全评估结果：模型未达到任何 Tracked or Critical Capability Levels（T/CCL）。

**阅读价值：**可用于了解该图像生成与编辑模型的架构来源、输入输出规格、分发渠道、基准评测方法与分数，以及官方列出的文本渲染、角色一致性、空间方位等已知限制和知识截止日期（Gemini 3.6 Flash 为 2026 年 3 月，部分领域限于 2025 年 1 月），便于选型与风险判断。

**证据与限制：**Elo 分数与 AutoRater 事实性结果为厂商自报评测，附置信区间但无第三方验证；训练数据、架构与安全细节均指向 Gemini 3.6 Flash 和 Gemini 3.1 Pro 等其他模型卡，本报告未给出；前沿安全结论基于相关模型的推断而非对 Nano Banana 2.1 的直接评估；报告发布于 2026 年 10 月，反映当时状态。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Nano-Banana-2-1-Model-Card.pdf)
