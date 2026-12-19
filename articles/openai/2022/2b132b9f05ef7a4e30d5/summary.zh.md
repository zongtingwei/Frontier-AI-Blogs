---
article_id: 2b132b9f05ef7a4e30d5
source_content_hash: 0294127e2721eecb612ba7d3ed593458966b6f82b9ebbbc07b0cbc73e52943ea
generated_at: '2026-12-19T06:33:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0294127e2721eecb612b
source_anchor: trained on 680,000 hours of multilingual and multitask supervised data
  collected from the web
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:15+00:00'
  source_content_hash: 0294127e2721eecb612ba7d3ed593458966b6f82b9ebbbc07b0cbc73e52943ea
  reading_scope: full_text
---

# Whisper 语音识别模型介绍

这是 OpenAI 2022 年介绍 Whisper 的博客：Whisper 是一个自动语音识别系统，用从网络收集的 68 万小时多语言多任务监督数据训练，采用编码器-解码器 Transformer 架构，输入音频按 30 秒分块转成 log-Mel 频谱图后送入编码器。模型可执行多语言转录、译英翻译、语言识别、短语级时间戳等任务，官方当时宣布开源模型和推理代码。约三分之一音频数据为非英语；在 LibriSpeech 等专项基准上不及专门优化的模型，但跨数据集的零样本测试错误率比那些模型少 50%，并在 CoVoST2 译英翻译上零样本超过当时的监督 SOTA。

**阅读价值：**了解 Whisper 的训练数据规模、架构设计和零样本鲁棒性表现，可用于评估语音转写与译英翻译应用场景，或作为开源模型二次开发与研究的起点。

**证据与限制：**内容为 2022 年发布时的介绍，不反映当前产品能力；性能结论为官方自报，未针对具体口音、噪声或技术语言场景给出细分数据；LibriSpeech 基准上不占优。

[原文](https://openai.com/index/whisper)
