# Gemini 2.5 Computer Use 模型卡：浏览器与移动端 UI 操作能力报告

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/b3f56bc303fcffdc7eb76903843f273565a8eb3a686686cd55195fa2816cc39d.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：Updated 7 October 2025

报告介绍 Gemini 2.5 Computer Use 模型，其基于 Gemini 2.5 Pro (06-2025)，通过后训练提升 UI 控制能力，主要针对浏览器交互优化。模型以文本提示、屏幕截图和历史操作为输入，输出函数调用形式的下一步 UI 动作（如鼠标点击、键盘输入）。评测采用 Online Mind2Web、WebVoyager、Android World 和 OSWorld：官方榜单上 Online-Mind2Web 为 69.0%、WebVoyager 为 88.9%；Browserbase 测得 Online-Mind2Web 65.7%、WebVoyager 79.9%，均高于报告对比的 Claude Sonnet 4.5/4 和 OpenAI Computer Using Agent Model；Android World 上 Google DeepMind 测得 69.7%。报告同时说明三类风险：网页中嵌入的提示注入等对抗性滥用、良性使用中的误操作（如点错按钮、错误填表可能导致任务失败或数据外泄）、以及生成敏感或有害内容。缓解措施包括训练模型识别高风险操作并遵循开发者系统指令请求用户确认、推理时安全监测与过滤系统、屏蔽非法或危险网站访问等。

### 用途

可用于了解该模型的能力边界、基准测试数字与对比结果，以及高风险操作用户确认、推理时安全过滤等产品级防护设计，为评估或集成 computer use 类智能体提供参考。

### 证据与限制

部分基准分数为自报结果，且 computer use 评测对运行环境和系统指令敏感；OS 控制当时尚未支持，OSWorld 无自测分数；模型继承基础模型幻觉、因果理解与复杂推理局限，知识截止日期为 2025 年 1 月；报告发布于 2025 年 10 月 7 日，仅反映当时状态。

[原文](https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-2-5-Computer-Use-Model-Card.pdf)
