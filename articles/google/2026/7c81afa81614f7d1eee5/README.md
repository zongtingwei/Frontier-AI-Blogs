# Gemini 3.5 Transcribe：智能语音转写模型发布

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-26

博客介绍发布 Gemini 3.5 Transcribe，定位为其最精确的语音转文本模型。模型直接将原始音频转为干净、格式化的文本，可处理自我纠正、去除填充词、识别自定义词汇、自动检测85种以上语言，并对预录音提供最多三位说话人的归属与词级时间戳（三人以上为实验性）。官方引用 Artificial Analysis 数据：流式平均词错率（WER）4.0%、非流式2.6%；相比前代 Chirp 3，FLEURS 基准流式 WER 5.50%、非流式5.04%，最终转写时间缩短70%。

### 用途

开发者可据此了解两个 API（Live API 实时流式、Interactions API 预录音处理）及在语音代理、实时字幕、通话后分析等场景的接入方式；产品端应用于 Gboard Rambler、Antigravity、Gemini macOS 应用等。

### 证据与限制

WER 与延迟数据来自 Artificial Analysis 及官方自报基准，企业客户反馈为自述；产品处于公开预览阶段，部分功能（如 Chrome 语音输入）尚未推出。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe)
