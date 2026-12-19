# OpenAI 发布 GPT-Realtime-2 等三款实时语音 API 模型

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-07

博客介绍 OpenAI 在 API 中推出的三款音频模型：GPT-Realtime-2 带 GPT-5 级推理、支持并行工具调用和 minimal 到 xhigh 五档推理力度（默认 low），上下文窗口从 32K 增至 128K；GPT-Realtime-Translate 将 70 多种输入语言实时翻译为 13 种输出语言；GPT-Realtime-Whisper 提供流式低延迟语音转文字。评测显示 GPT-Realtime-2（high）在 Big Bench Audio 上比 GPT-Realtime-1.5 高 15.2%，（xhigh）在 Audio MultiChallenge 上高 13.8%。定价分别为 32/64 美元每百万音频输入/输出 token、每分钟 0.034 美元和 0.017 美元。

### 用途

开发者可据此选择模型搭建语音助手、实时多语言翻译和直播字幕等应用，并了解各档推理力度、上下文长度、定价和安全机制（主动分类器、Agents SDK 自定义护栏、EU 数据驻留）以便评估接入方案。

### 证据与限制

性能提升数字来自 OpenAI 自报的音频评测结果，非第三方独立验证；文中 Zillow、Deutsche Telekom、Priceline、Vimeo 等应用场景属于合作方在测或在建中的描述，博客未给出实际上线效果数据；文中 Playground 演示为限时提供。

[原文](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api)
