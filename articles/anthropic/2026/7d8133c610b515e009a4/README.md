# advisor 策略：以 Opus 为顾问、Sonnet/Haiku 为执行者降低智能体成本

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-09

博客介绍 advisor 策略：Sonnet 或 Haiku 作为执行者端到端运行任务，遇到难以解决的问题时调用 Opus 作为顾问获取计划、修正或停止信号，顾问不调用工具、不产出面向用户的输出。官方在 Claude Platform API 推出 advisor_20260301 服务端工具，模型切换在同一次 /v1/messages 请求内完成，可通过 max_uses 限制调用次数。评测显示 Sonnet 加 Opus 顾问在 SWE-bench Multilingual 上比 Sonnet 单独高 2.7 个百分点、单任务成本降 11.9%；Haiku 加 Opus 顾问在 BrowseComp 得 41.2%，超过其单独得分 19.7% 的一倍，但成本比 Sonnet 单独低 85%。

### 用途

开发者可参考在 Messages API 中声明 advisor_20260301 工具实现该策略：顾问 token 按顾问模型费率单独计费，token 在 usage 块中分列便于追踪；适合高频任务中平衡智能与成本，官方建议用自有评测集对比 Sonnet 单独、Sonnet+Opus 顾问与 Opus 单独的表现。

### 证据与限制

数据来自 Anthropic 官方在特定基准（SWE-bench Multilingual、BrowseComp、Terminal-Bench 2.0）上的评测，各基准在思考开关、系统提示、尝试次数等设置上不同；advisor 工具当时以 beta 形式提供（需 anthropic-beta: advisor-tool-2026-03-01 头），客户端引语为企业自报结果，实际效果因任务而异。

[原文](https://claude.com/resources/articles/the-advisor-strategy)
