---
article_id: aca19848d698d837b3fd
source_content_hash: e0b2788b2cd37fb46af68c9f9edfbe2c9f4bc90fe2d34324c86f3c34ac01f4a9
generated_at: '2026-12-17T05:36:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e0b2788b2cd37fb46af6
source_anchor: Our first full-duplex model that can see, listen, and talk at the same
  time
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:41+00:00'
  source_content_hash: e0b2788b2cd37fb46af68c9f9edfbe2c9f4bc90fe2d34324c86f3c34ac01f4a9
  reading_scope: full_text
---

# Gemini Live 1 与 Gemini Live Duplex 1 实时音视频对话模型

博客介绍两款基于 Gemini 4 Live 的模型：Live 1 面向生产语音智能体，支持70多种语言和2000多种声音；Duplex 1 主要优化英语，可边看、边听、边说，支持倾听提示与双向打断。官方称 Duplex 1 在 Full-Duplex-Bench v1.5 平均得分88.4%，Live 1 的 Tau-Bench 3.0 Voice 任务完成率由79.2%升至88.0%，并发布联合评测实时音视频的 LiveAV-Bench；两者支持缓存输入95%折扣及 SynthID 音频水印。

**阅读价值：**开发者当时可通过 Google AI Studio、Live Interactions API 等构建实时协作或生产语音智能体；Live 1 也在移动端 Gemini 应用分批更新，适合多语言任务执行与持续视听交互。

**证据与限制：**排名和得分来自官方引用的榜单与评测，不等同于所有真实场景表现；Duplex 1 主要优化英语，LiveAV-Bench 是新提出的基准。连续音视频流也带来误认同有害内容和实时监控等安全问题，需结合模型卡评估。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1)
