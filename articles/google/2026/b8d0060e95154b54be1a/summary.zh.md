---
article_id: b8d0060e95154b54be1a
source_content_hash: 9923df8de27776140d9980288cf9b972c6debb30c0e080b17679fea944e5fcdb
generated_at: '2026-12-03T02:37:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9923df8de27776140d99
source_anchor: with extended capabilities from Gemini 4 Hydrogen. For more information
  about the model architecture, see the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-03T02:37:26+00:00'
  source_content_hash: 9923df8de27776140d9980288cf9b972c6debb30c0e080b17679fea944e5fcdb
  reading_scope: full_text
---

# Gemini 4 Audio（Live 与 Live Translate）模型卡中文摘要

该报告为 Gemini 4 Audio（Live、Live Translate）模型卡，发布于2026年12月。Gemini 4 Live 面向规模化与成本效率，结合对话智能、流畅对话与视觉定位；Gemini 4 Live Translate 提供70多种语言的实时语音到语音翻译。模型主要基于 Gemini 3 Pro，并扩展了 Gemini 4 Hydrogen 的能力。两个变体均支持最多128K token 上下文窗口和64K token 输出：Live 接受音频、图像、视频和文本输入，Live Translate 仅接受音频输入。报告未给出具体评测数值，仅说明模型经过多类评测（自动与人工评测、专家团队人工评测、儿童安全评测、红队测试），并援引 Google AI 原则与生成式 AI 政策。前沿安全评估基于对 Gemini 3.7 Flash 和 Gemini 4 Hydrogen 的评测结果，认为 Gemini 4 Audio 不太可能达到任何 Tracked 或 Critical Capability Levels（T/CCLs）。已知限制包括基础模型通病（如幻觉）、越狱抵抗仍在改进、偶发延迟或超时，扩展能力版本可能消耗更多 token，知识截止日期为2025年1月。

**阅读价值：**可用于了解 Gemini 4 Audio 两个变体的定位、输入输出规格、分发渠道（Google Antigravity、Gemini API、Gemini App、Google AI Studio、Google Search Live，以及 Live Translate 的 Google Translate、Google Meet 等）、安全评估方式和已知限制，为使用或集成决策提供参考。

**证据与限制：**报告未提供训练数据集细节、硬件软件信息、具体评测基准与数值结果，均需查阅 Gemini 3 Pro、Gemini 4 Hydrogen 及各自 Evals & Methodology 文档；前沿安全结论基于对相关模型的间接推断而非针对本模型的直接评测；报告说明模型卡可能随更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Audio-Model-Card.pdf)
