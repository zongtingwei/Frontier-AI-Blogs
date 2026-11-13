# Perplexity 如何利用 Realtime API 支持每月数百万次语音会话

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-25

文章介绍 Perplexity 将 Realtime-1.5 用于语音产品的工程经验，涵盖长上下文、跨平台音频、真实噪声环境和工具调用。团队把资料拆成约 2,000 token 的小块增量输入，并用 Rust SDK 统一音频处理，以减少上下文丢失和客户端差异。交互上通过语音锁保留用户发言权，同时将核心工具控制在十个以内，以结构化 JSON 分离口播内容与行为标记。

### 用途

为语音助手开发提供具体排查方向：上下文分块与角色语义、统一音频管线、噪声环境下的语音活动检测，以及工具输出格式。

### 证据与限制

属于团队生产实践自述，未提供受控对照或量化性能数据；文章也承认长上下文、多工具和高推理需求任务仍有改进空间。

[原文](https://developers.openai.com/blog/realtime-perplexity-computer)
