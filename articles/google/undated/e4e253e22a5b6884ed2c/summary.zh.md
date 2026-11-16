---
article_id: e4e253e22a5b6884ed2c
source_content_hash: 86bc96cdf66e32278c2f036d43ebee194c7130d608037b471193b066403104cd
generated_at: '2026-11-16T15:47:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 86bc96cdf66e32278c2f
source_anchor: Gemini 3.8 Audio is based on Gemini 3 Pro.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:15+00:00'
  source_content_hash: 86bc96cdf66e32278c2f036d43ebee194c7130d608037b471193b066403104cd
  reading_scope: full_text
---

# Gemini 3.8 Audio（Live、Live Extended Thinking、Flash TTS、Flash-Lite TTS）模型卡报告

报告介绍 Gemini 3.8 Audio 系列，包括 Live、Live Extended Thinking、Flash TTS 和 Flash-Lite TTS 四个模型，均基于 Gemini 3 Pro，于 2026 年 9 月发布。Live 与 Live Extended Thinking 接受音频、图像、视频和文本输入，上下文窗口最高 128K token，输出音频和文本（64K token）；带 Live Avatar 功能时可输出音频、视频和文本（24K token），可基于配置的图像和音频输入生成自然头部动作与语音同步的表达性视频。Flash TTS 和 Flash-Lite TTS 接受最高 8K token 的文本输入，输出音频（64K token）。各模型通过 Gemini API、Gemini App、Google AI Studio、Gemini Enterprise Agent Platform 等渠道分发。安全方面，报告称基于对 Gemini 3.7 Flash 的前沿安全评估，这些模型未达到任何 Tracked 或 Critical Capability Levels（T/CCL）。知识截止日期为 2025 年 1 月。

**阅读价值：**了解该音频系列模型的输入输出规格、上下文窗口、分发渠道、Live Avatar 功能的用途限制（仅支持数分钟连续交互）以及前沿安全评估结论，可用于评估模型选型和使用边界。

**证据与限制：**架构、训练数据、硬件软件、风险缓解和安全政策等细节均指向 Gemini 3 Pro 模型卡，本报告未给出具体评测数值或基准结果。前沿安全结论系借由 Gemini 3.7 Flash 评估外推，理由是未观察到有意义的新能力。报告可能随模型更新而修订。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-8-Audio-Model-Card.pdf)
