# Claude Fable 5.1 与 Mythos 5.1 发布说明

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-01

博客介绍，Fable 5.1 接替 Fable 5，面向长时运行的智能体编程、知识工作和研究；Mythos 5.1 同期面向 Project Glasswing 参与者。两者默认上下文为 100 万 token，最大输出 128K，始终启用自适应思考，每百万 token 价格 10/50 美元，缓存读取降至 0.25 美元。Fable 5.1 当时上线四个指定平台；`tool_choice` 的 `any`、`tool` 会返回 400，思考块只能回传原模型或更新模型。

### 用途

便于评估模型迁移、上下文与输出容量及 API 成本，并避免工具选择和思考块回传的不兼容调用。

### 证据与限制

未提供基准测试或质量提升证据；Mythos 5.1 仅限项目参与者，价格与平台范围均为博客当时信息。

[原文](https://claude.com/changelog/claude-fable-5-1-and-mythos-5-1)
