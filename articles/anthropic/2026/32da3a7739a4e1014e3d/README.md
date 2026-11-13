# Claude Platform 上的智能体可观测性

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-14

文章宣布 Claude Platform 的 OpenTelemetry 追踪当时进入公开测试，覆盖 Managed Agents、Messages API 和 Anthropic SDK。追踪记录模型调用、工具使用等步骤的延迟、令牌数及标识，并按 GenAI 语义约定发送至支持标准 OTLP 端点的工具。团队可将智能体轨迹与应用日志和指标统一查看，用于排查故障、构建生产评估及监控组织用量；不同接入方式的配置要求有所区别。

### 用途

适合设计跨服务的智能体观测体系，帮助把质量评估、性能诊断和用量监控建立在可追踪的执行记录上。

### 证据与限制

文章描述的是公开测试阶段功能，未详述数据保留和敏感信息处理规则；Ramp 引述的效率改善来自其 Reflect 系统在部分智能体上的实践，不能归因于此次原生追踪功能本身。

[原文](https://claude.com/resources/articles/agent-observability-on-the-claude-platform)
