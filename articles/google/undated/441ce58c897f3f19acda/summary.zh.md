---
article_id: 441ce58c897f3f19acda
source_content_hash: 3fd79264b0bf1bf0293b6b6037a27712d989ba5856c9574f2adffed037cba715
generated_at: '2026-11-16T15:49:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3fd79264b0bf1bf0293b
source_anchor: Gemini 4 Hydrogen is adapted from Gemini 4 Carbon. For more information
  about the model architecture
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:05+00:00'
  source_content_hash: 3fd79264b0bf1bf0293b6b6037a27712d989ba5856c9574f2adffed037cba715
  reading_scope: full_text
---

# Gemini 4 Hydrogen 模型卡：轻量级智能体与编码模型报告

报告介绍 Gemini 4 Hydrogen，这是从 Gemini 4 Carbon 适配而来的快速执行型模型，定位为日常编码与智能体工作流的快速执行，与面向深度长程推理的前沿模型 Gemini 4 Carbon 和 Argon 形成互补。输入输出统一上下文窗口最高 1M token，默认同步输出最高 64K token，可通过后台长解码扩展至 1M；支持文本、图像、音频和视频输入，并提供四个思考级别。发布于 2026 年 11 月，分发渠道包括 Gemini 应用、Gemini API、Google AI Studio、Google Sheets 等。知识截止日期为 2026 年 3 月。评测覆盖智能体编码、知识工作、计算机使用、多模态理解、科学与数学及推理基准，但报告未给出具体基准分数。内部自动安全评测显示，相比 Gemini 3.8 Flash，多模态（图像到文本）安全提升 7.00 个百分点，多语言安全提升 1.10 个百分点，但无正当理由拒绝增加 5.57 个百分点，尤其多模态场景；报告说明评测方法已改进，结果与以往模型卡不可直接比较。Frontier Safety 评估中，MCC 评估未发现相对 Gemini 4 Argon 有实质能力提升，因此未开展全套关键能力评估；但针对 CBRN（生物信息风险）和网络安全领域做了定向评估，结论为均未达到 CCL，但均触及 CCL 警戒阈值，需持续部署缓解措施。已知局限包括幻觉、越狱抵抗仍在改进、偶发变慢或超时、高思考级别下 token 消耗更高。

**阅读价值：**可用于快速了解该模型的定位（快速智能体执行与日常编码）、上下文与输出规格、分发渠道及四档思考级别；安全评测具体数值和 Frontier Safety 的 CBRN/网络评估结论对评估模型部署风险、对比 Gemini 3.8 Flash 与 4 Argon 的安全基线有直接参考价值。

**证据与限制：**报告未包含具体基准测试分数，详细结果需查阅外部评测方法页面；安全评测均为自动评测，非人工评测或红队测试；安全结果因评测方法更新，与以往模型卡不可直接比较；训练数据、架构、硬件等信息均转引 Gemini 4 Carbon 模型卡；模型卡说明会随模型更新而修订，内容反映 2026 年 11 月发布时的状态。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Hydrogen-Model-Card.pdf)
