---
article_id: ef935fda21318cae55da
source_content_hash: d33959cb85daf6eabaacd1df44bfdfd2625a4b50eb501b545cb9ea3985764477
generated_at: '2026-11-13T07:30:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 89ffffc6a8186d
source_anchor: developers can also instruct the text-to-speech model to speak in a
  specific way
validation: schema, Chinese text, exact source anchor, source version
---

# API推出新一代语音转写与语音合成模型

文章介绍当时发布的gpt-4o-transcribe、gpt-4o-mini-transcribe和gpt-4o-mini-tts，分别支持语音转写与可按指令调整表达方式的语音合成。官方报告转写模型在包括FLEURS的基准上较Whisper降低词错误率，并强调口音、噪声和不同语速下的识别改进。文章还说明音频训练、蒸馏及强化学习方法，并介绍通过Agents SDK接入语音智能体的路径。

**阅读价值：**可帮助开发者理解转写加文本推理再合成语音的集成方式，并区分转写准确率、声音表达控制和低延迟语音交互的需求。

**证据与限制：**提供的文本没有具体WER数值或各场景误差分布，基准优势不保证所有录音效果；当时语音合成仅支持预设合成声音，自定义声音属于探索计划。

[原文](https://openai.com/index/introducing-our-next-generation-audio-models)
