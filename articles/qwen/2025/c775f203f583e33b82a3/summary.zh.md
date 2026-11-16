---
article_id: c775f203f583e33b82a3
source_content_hash: 48add82d16e25ffc6424c5a396997a48389267dc8705a1d93137d1966ced702b
generated_at: '2026-11-16T12:47:11+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 48add82d16e25ffc6424
source_anchor: Trained on a large-scale dataset encompassing over millions of hours
  of speech, Qwen-TTS achieves human-level naturalness and expressiveness
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:10+00:00'
  source_content_hash: 48add82d16e25ffc6424c5a396997a48389267dc8705a1d93137d1966ced702b
  reading_scope: full_text
---

# Qwen-TTS：支持中英双语与三种中文方言的语音合成

博客介绍 Qwen-TTS（qwen-tts-latest 或 qwen-tts-2025-05-22）通过 Qwen API 提供，训练数据超过数百万小时语音，宣称达到人类水平的自然度与表现力，可根据输入文本自动调整韵律、节奏与情感。当时支持 7 个中英双语音色，包括 Dylan（北京话）、Jada（上海话）、Sunny（四川话）三种方言音色。官方在 SeedTTS-Eval 上报告各音色的 WER 与 SIM 指标，如 Cherry 中文 WER 1.209。

**阅读价值：**提供 dashscope SDK 调用语音合成并下载音频的完整代码示例，可用于为中英及方言文本生成语音；SeedTTS-Eval 指标可用于对比不同音色的准确性与相似度。

**证据与限制：**自然度为官方自报的基准指标，非主观听感测试；方言与音色范围为博客发布时的情况，更多语言当时尚未发布。

[原文](https://qwenlm.github.io/blog/qwen-tts)
