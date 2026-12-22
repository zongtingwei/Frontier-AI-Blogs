# Claude Opus 5.6 与 Sonnet 5.6 结构化输出行为变更

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-21

官方变更日志介绍 Claude Opus 5.6 和 Claude Sonnet 5.6 改用 Structured Outputs v2，属破坏性变更：API 不再保证响应一定符合你的 schema，适用于 JSON 输出和严格工具调用。当响应无法匹配 schema 时，会以新的 stop reason `schema_enforcement_failed` 结束；在 Amazon Bedrock 上则暂时返回 400 错误。

### 用途

帮助使用结构化输出或严格工具调用的开发者了解 API 保证的变化，及时处理新的停止原因和 Bedrock 的 400 错误，避免应用崩溃。

### 证据与限制

仅描述这两个模型版本的结构化输出变更，Bedrock 返回 400 错误标注为暂时行为，可能后续调整。

[原文](https://claude.com/changelog/structured-outputs-v2)
