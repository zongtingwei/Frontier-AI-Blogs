# Claude Sonnet 5.5 发布博客：性能、成本与安全介绍

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

博客介绍 Claude Sonnet 5.5 为 Claude 5.5 家族第二款模型，定位为比 Opus 5.5 更快更便宜的日常任务模型。官方报告称其速度比 Sonnet 5 快 30% 以上，每任务成本最多降低 30%，Terminal-Bench 4.0 得分 70.6%（Sonnet 5 为 10.3%），FrontierCode、CursorBench、GDPval-AA 等评测也有提升。定价为每百万输入 2 美元、输出 10 美元，缓存读取 0.10 美元；并首次为 Sonnet 系列部署网络安全防护、防蒸馏分类器与 preserved thinking。

### 用途

了解该模型在各基准上的得分、相对 Sonnet 5 与 Opus 5.5 的成本效率对比、effort 级别设置（应用默认 Medium，平台默认 High），以及迁移注意事项（如关闭 thinking 需改用 between_tools 设置）和各平台上线的可用信息。

### 证据与限制

性能数据来自 Anthropic 自报及第三方（Artificial Analysis、Surge AI）评测，部分第三方测试使用了含结构化输出 bug 的预发布部署；客户引用（Epic、Unity、Slack 等）为其自测效率报告，非独立验证。官方同时指出 Opus 5.5 在需要持续判断的复杂开放式工作中仍明显更强，且行为审计约 1850 个场景无法覆盖所有潜在倾向。

[原文](https://www.anthropic.com/claude-sonnet-5-5)
