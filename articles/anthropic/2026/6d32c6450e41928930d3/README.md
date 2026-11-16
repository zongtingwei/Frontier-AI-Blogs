# Claude 模型选型：如何搭配 Fable、Opus、Sonnet 与 Haiku

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-09

博客建议多数编程与知识任务从 Opus 5.5 的 medium 努力级别起步，范围明确的任务选 Sonnet 5.5，简单高频任务选 Haiku 5.5，困难技术项目再评估 Fable 5.2。文章强调先提供自动验证，再调整努力级别或升级模型，并结合缓存、上下文和子代理分工计算每项完成任务的成本。官方报告在 FrontierCode 2.0 上，Fable 5.2 的 high 与 Opus 5.5 的 max 得分接近，前者每任务成本约为后者一半。

### 用途

可据此设计模型路由和选型实验：抽取真实任务、设定结果检查、比较多个努力级别的完成成本，并在切换前检查缓存重建、推理块兼容及 API 参数限制。

### 证据与限制

价格、模型可用性和接口行为均为博客当时的介绍。成本与得分来自官方特定基准或内部测试，不能直接推广到实际业务；顾问模型及多代理组合也未必优于单模型，需按自身任务验证。

[原文](https://claude.dev/blog/which-claude-model-should-you-build-with)
