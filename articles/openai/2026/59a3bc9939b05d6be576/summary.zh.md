---
article_id: 59a3bc9939b05d6be576
source_content_hash: bd31299072655a95c78913c42a0a92348cd6ed8e55188b81d83b2d0cb0037563
generated_at: '2026-12-19T06:30:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bd31299072655a95c789
source_anchor: with native support for full-duplex video
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:16+00:00'
  source_content_hash: bd31299072655a95c78913c42a0a92348cd6ed8e55188b81d83b2d0cb0037563
  reading_scope: full_text
---

# GPT-Live-1.2 语音模型发布：支持全双工视频与屏幕共享

博客介绍 GPT-Live-1.2 将全双工音频架构扩展到视频，使模型在语音对话中同时监听、说话并处理摄像头画面或共享屏幕，并可把复杂推理任务委派给前沿模型。该模型成为 Plus、Pro、Business、Enterprise 用户的默认语音模型，支持 iOS 和 Android 上的实时视频与屏幕共享；GPT-Live-1.2 Quip 为 Free 和 Go 用户默认模型。官方报告其在 5 项视频基准中的 4 项和 5 项语音基准中的 4 项得分高于或持平被评估的其他模型，并新增多语言语音，使 ChatGPT 达到 11 种语言共 41 个语音。

**阅读价值：**帮助用户了解全双工视频的使用方式（如分步指导、翻译文字、屏幕共享）和 API 集成方法，包括 speech_eagerness 参数调节响应节奏；开发者可据此构建能同时听说看的语音代理。

**证据与限制：**基准分数与竞品对比为官方自报数据，部分竞品分数取自其博客或论文，评测协议有适配调整；官方承认实时视频可能漏看快速动作、误读小字或误判步骤完成情况。安全评测由官方自行开展，相关无障碍应用为第三方试用反馈，不代表普遍效果。

[原文](https://openai.com/index/introducing-gpt-live-1-2)
