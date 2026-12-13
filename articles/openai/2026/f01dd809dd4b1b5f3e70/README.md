# Prompting：ChatGPT 与 Codex 提示词编写指南

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-10

博客介绍 ChatGPT 的提示词编写方法：提示可以是问题、指令或目标，无需固定格式，并建议按目标、上下文、输出和边界四部分补充信息。内容还涵盖用后续消息迭代改进结果、Codex 的 steer 与 queue 消息机制、语音听写，以及针对聊天、ChatGPT Work 和 Codex（IDE、CLI、云、GitHub PR 审查等）的具体示例工作流。

### 用途

可作为编写有效提示词的操作手册：学习如何描述期望结果、附加文档/图片/联网搜索等上下文、设置关键边界、要求最终自检，以及在 Codex 中利用 /plan、/review、截图原型和云端重构等具体工作流。

### 证据与限制

内容为官方使用指南，示例效果未给出量化评测；插件、连接源、Goal mode 等功能 availability 依计划与工作区设置而定；Codex 运行在沙箱中且云任务默认关闭联网。

[原文](https://learn.chatgpt.com/docs/prompting)
