---
article_id: 8fa46e4d48e95360b343
source_content_hash: 6f6de33462f4220c7d3edba3cabeb4a33aa63e05d3aeee29869c5b6f2dbd8777
generated_at: '2026-12-11T03:19:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6f6de33462f4220c7d3e
source_anchor: Built for batch transcription on audio up to 8 hours long,
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:03+00:00'
  source_content_hash: 6f6de33462f4220c7d3edba3cabeb4a33aa63e05d3aeee29869c5b6f2dbd8777
  reading_scope: full_text
---

# Gemini Transcribe 1 与 Gemini Transcribe Live 1 模型卡：语音转文本能力报告

报告介绍 Gemini Transcribe 1 和 Gemini Transcribe Live 1 两个语音转文本（ASR）模型，均由 Gemini 3 Pro 适配微调而来，架构、训练数据、硬件与软件细节均沿用 Gemini 3 Pro 模型卡。Gemini Transcribe 1 面向批量转录，支持最长 8 小时音频，上下文窗口达 1M token，最大输出 256K，提供词级时间戳；对 15 分钟以内的录音支持最多 8 个说话人分离（diarization）。Gemini Transcribe Live 1 面向实时流式场景，如级联语音代理和实时电话通话（8kHz 电话音频），上下文窗口 32K，最大输出 8K，强化对短促嘈杂语音回复及字母数字串的识别。评测方法详见官方 Evals & Methodology 文档，报告本身未给出具体基准数值。模型支持语言为：Transcribe 1 支持 93 种语言，Live 1 支持 88 种。边界包括：基础模型常见的不准确或幻觉风险、偶发延迟或超时；低资源方言和嘈杂环境下准确率可能下降；说话人分离仅限 15 分钟以内批量转录，更长录音可能出现截断、说话人过度切分或时间戳漂移；实时流式会话有连接时长限制。知识截止日期为 2025 年 1 月。前沿安全评估基于 Gemini 3.1 Pro 与 Gemini 3.7 Flash 的结果推断，认为 Transcribe 模型相比二者无有意义的新能力或显著性能提升，不太可能达到任何 Tracked 或 Critical Capability Levels（T/CCLs）。报告发布于 2026 年 12 月。

**阅读价值：**帮助开发者与企业在选型语音转文本方案时了解两个模型的定位差异：批量长音频转录选 Transcribe 1（词级时间戳与说话人分离），实时流式与语音代理场景选 Live 1；同时了解 15 分钟说话人分离上限、语言覆盖数量和低资源方言准确率等使用边界。

**证据与限制：**报告未提供具体评测基准数值，评测细节需另行参考官方 Evals & Methodology 文档；架构、训练数据、硬件软件、风险与缓解措施均转引 Gemini 3 Pro 模型卡。前沿安全结论系基于 Gemini 3.1 Pro 与 Gemini 3.7 Flash 的间接推断，而非对 Transcribe 模型的直接 T/CCL 评测。内容为官方自报信息，发布于 2026 年 12 月。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-Transcribe-1-Model-Card.pdf)
