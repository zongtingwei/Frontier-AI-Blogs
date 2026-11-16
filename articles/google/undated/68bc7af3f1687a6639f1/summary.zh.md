---
article_id: 68bc7af3f1687a6639f1
source_content_hash: ad79e70095df3400ef64ad3a60ad9c442f8acd39224a0008ba7b7298fef3acd3
generated_at: '2026-11-16T15:48:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ad79e70095df3400ef64
source_anchor: optimized for high-volume, latency-sensitive tasks like dialogue
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:42+00:00'
  source_content_hash: ad79e70095df3400ef64ad3a60ad9c442f8acd39224a0008ba7b7298fef3acd3
  reading_scope: full_text
---

# Gemini 3.5 Audio（Live Translate、Transcribe、Transcribe Live）模型卡

该报告介绍 Gemini 3.5 Audio 系列，包含 Live Translate、Transcribe 和 Transcribe Live 三个模型，均基于 Gemini 3 Pro 构建，面向高并发、低延迟任务优化。Live Translate 接收音频与文本，上下文窗口最高 128K token，输出音频与文本（64K token），用于实时低延迟口译；Transcribe 和 Transcribe Live 上下文窗口最高 96K token，输出文本（32K token），适用于实时上下文感知转录、语音代理功能和低延迟对话代理。分发渠道包括 Gemini API、Google AI Studio、Google Translate、Vertex AI、Google Search Live 及 Google Workspace 等。报告描述了已知限制：Live Translate 的声音可能不一致、在长时间停顿后变化或在多说话人场景中固着于同一声音，语言检测在非母语口音、相似语言或快速语言切换时可能出错，背景噪声可能引入翻译音频伪影；Transcribe 系列可能出现基础模型的幻觉及偶发超时。知识截止日期为 2025 年 1 月。安全方面，报告称经内部评估和红队测试，并援引对 Gemini 3.1 Pro 与 3.7 Flash 的前沿安全评估，认为这三个模型未达到 Frontier Safety Framework 中的任何 T/CCL 能力级别。

**阅读价值：**开发者可据此了解三个音频模型各自的功能定位、输入输出规格（上下文与 token 上限）、分发渠道和适用场景，评估其用于实时翻译、实时转录或低延迟语音代理的可行性；报告中的已知限制可用于预判多说话人、口音切换和噪声环境下的风险。

**证据与限制：**报告未提供具体评测基准的数值结果，训练数据、架构细节均指向 Gemini 3 Pro 模型卡而非本报告；前沿安全结论依赖对 Gemini 3.1 Pro 和 3.7 Flash 的评估而非直接评估这三个模型本身；已知限制由 Google 自述，知识截止日期为 2025 年 1 月。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-3-5-Audio-Model-Card.pdf)
