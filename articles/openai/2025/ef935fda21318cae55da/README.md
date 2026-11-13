# API推出新一代语音转写与语音合成模型

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-20

文章介绍当时发布的gpt-4o-transcribe、gpt-4o-mini-transcribe和gpt-4o-mini-tts，分别支持语音转写与可按指令调整表达方式的语音合成。官方报告转写模型在包括FLEURS的基准上较Whisper降低词错误率，并强调口音、噪声和不同语速下的识别改进。文章还说明音频训练、蒸馏及强化学习方法，并介绍通过Agents SDK接入语音智能体的路径。

### 用途

可帮助开发者理解转写加文本推理再合成语音的集成方式，并区分转写准确率、声音表达控制和低延迟语音交互的需求。

### 证据与限制

提供的文本没有具体WER数值或各场景误差分布，基准优势不保证所有录音效果；当时语音合成仅支持预设合成声音，自定义声音属于探索计划。

[原文](https://openai.com/index/introducing-our-next-generation-audio-models)
