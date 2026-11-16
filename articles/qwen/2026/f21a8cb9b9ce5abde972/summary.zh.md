---
article_id: f21a8cb9b9ce5abde972
source_content_hash: 2589f3be229954bf9ccc9a8d0708fa8b3a646df3d01d34a4b64b9adc7ebe266f
generated_at: '2026-11-16T08:43:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2589f3be229954bf9ccc
source_anchor: Average speech-to-speech per-token latency is reduced to to 2.8 seconds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:09+00:00'
  source_content_hash: 2589f3be229954bf9ccc9a8d0708fa8b3a646df3d01d34a4b64b9adc7ebe266f
  reading_scope: full_text
---

# Qwen3.5-LiveTranslate：实时多模态同声传译模型发布

博客介绍 Qwen3.5-LiveTranslate-Flash，一个基于 Qwen3.5-Omni Thinker-Talker 架构的实时同声传译模型，可结合音频与视觉上下文进行翻译。相比前代 Qwen3-LiveTranslate，输入音频与输出文本语言从 18 种扩展到 60 种，输出语音语言从 10 种扩展到 29 种；通过 Readable Unit 流式策略将语音到语音的平均每 token 延迟降至 2.8 秒（首 token 延迟减少 3.45 秒，每 token 延迟减少 1.88 秒），并支持实时跨语言音色克隆和可动态配置的热词（最多 1,000 个）。博客还在 FLEURS、CoVoST2 等基准上报告其离线翻译准确率高于主流商用大语音模型，并提供 DashScope WebSocket API 示例代码。

**阅读价值：**可用于了解多模态同传模型的技术方案（流式分块输入、Readable Unit 粒度控制、音色克隆三种模式）与延迟优化思路；示例代码展示如何通过 DashScope 接入实时翻译服务，包括热词配置和图像帧输入，适合开发会议、直播、在线课堂等场景的实时翻译应用。

**证据与限制：**性能数据为官方自报，博客未给出具体基准数值或与竞品的详细对比表；延迟与准确率结果依赖其测试设置，实际效果因场景、口音和术语密度而异；可视化演示（旅行、文言文、视觉消歧等）为官方展示案例，不代表普遍表现；API 服务可用性以阿里云当前文档为准。

[原文](https://qwen.ai/blog?id=qwen3.5-livetranslate)
