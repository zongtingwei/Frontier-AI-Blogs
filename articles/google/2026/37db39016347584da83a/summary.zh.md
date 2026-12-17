---
article_id: 37db39016347584da83a
source_content_hash: b8f9fa016857ae5720648d42911e48158103db1a36d37fd0c260f649fe6effb7
generated_at: '2026-12-17T05:51:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b8f9fa016857ae572064
source_anchor: It is built for scale and cost efficiency, combining conversational
  intelligence
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:51:16+00:00'
  source_content_hash: b8f9fa016857ae5720648d42911e48158103db1a36d37fd0c260f649fe6effb7
  reading_scope: full_text
---

# Gemini Live 1 模型卡：实时语音与交互音频能力说明

报告介绍 Gemini Live 1，一个面向实时语音与交互音频的 Gemini 系列模型，结合对话智能、流畅对话与视觉定位（visual grounding），主打规模化与成本效率。模型主要基于 Gemini 3 Pro，并扩展了 Gemini 4 Hydrogen 的能力；输入支持音频、图像、视频与文本，上下文窗口最高 128K token，输出为音频和文本，最高 64K token。知识截止日期为 2025 年 1 月。模型通过 Gemini API、Gemini App 和 Google AI Studio 分发。报告指出模型可能存在基础模型的常见缺陷（如幻觉），可能有偶发的缓慢或超时问题，扩展能力有时会消耗更多 token；扩展能力可能偶尔使用更多 token。安全方面开展了训练/开发评测、专家人工评测和儿童安全评测，并结合 red teaming 活动。前沿安全评估基于对 Gemini 3.7 Flash 和 Gemini 4 Hydrogen 的评测结果，报告认为 Gemini Live 1 未达到任何 Tracked 或 Critical Capability Levels（T/CCLs）。

**阅读价值：**帮助开发者和企业了解该模型的输入输出规格（128K 上下文、64K 输出）、分发渠道与使用条款，以及在幻觉、超时、token 消耗等方面的已知限制，便于评估其在实时语音对话场景的适用性。

**证据与限制：**报告大量细节（训练数据、硬件、软件、风险与缓解措施）均指向 Gemini 3 Pro 与 Gemini 4 Hydrogen 的模型卡，本卡未提供独立数据；评测基准与安全评测的具体数值需另见官方 Evals & Methodology 文档；前沿安全结论基于相关模型的间接评测，属官方自报结果。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Live-1-Model-Card.pdf)
