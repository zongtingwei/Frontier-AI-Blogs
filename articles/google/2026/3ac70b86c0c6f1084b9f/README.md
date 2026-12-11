# Gemini Transcribe 1 系列提升实时与批量转写

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-10

Google 当时发布 Gemini Transcribe Live 1 与 Transcribe 1：前者面向 8kHz 电话和实时语音代理，后者支持最长 8 小时音频、词级时间戳及 15 分钟以内录音的最多 8 人分离；两者支持最多 1000 个自定义术语，分别覆盖 88 和 93 种语言。官方报告 Live 1 在 Voice Arena 流式 WER 与实体准确率居首，Artificial Analysis 流式 WER 为 2.6%；批量版为 2.2%，并称处理速度较上代快约 30%。模型当时通过 Gemini API、AI Studio、企业平台及部分消费产品推出。

### 用途

可据此选择实时电话转写或长录音批处理，并评估术语偏置、语言识别、字幕对齐、合规审查和多说话人标注需求。

### 证据与限制

准确率、排名与提速均来自官方转述的特定基准，不等于所有音频表现；8 人分离仅限 15 分钟以内录音，早期合作案例也未给出独立效果数据。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1)
