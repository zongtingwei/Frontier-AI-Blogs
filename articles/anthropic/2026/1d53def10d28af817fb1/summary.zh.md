---
article_id: 1d53def10d28af817fb1
source_content_hash: c60263302b835912398064abdf96041ae3dde8594cf5b3c591aed8f70730a3b7
generated_at: '2026-11-13T06:20:06+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: bbf2a3405ed436
source_anchor: The new session endpoints return a consolidated, server-hosted transcript
  for each Cowork and Claude Code session
validation: schema, Chinese text, exact source anchor, source version
---

# Compliance API 覆盖范围扩展至 Claude Cowork 与 Claude Code

文章介绍 Compliance API 新增会话端点，把 Cowork 与 Claude Code 的提示、回复、工具活动及身份、时间等元数据汇总为服务器托管记录，供企业审计与电子取证使用。正文发布时仍属公测，8月26日更新注明 Cowork 桌面、网页和移动端及 Claude Code CLI、桌面端已全面开放，Microsoft 365 插件与 Claude Science 仍在测试。新增端点沿用既有访问密钥，并可与 OpenTelemetry 并行使用。

**阅读价值：**帮助企业合规团队确定可集中导出的会话内容、身份信息与产品端覆盖范围，减少为各个使用界面分别建设日志系统的需求。

**证据与限制：**正文公测范围明确排除 Claude Code 网页版、经 Claude Platform 使用的 Code，以及 Bedrock、Vertex AI、Foundry 会话；顶部更新未明确修改这些排除项，不能推断所有渠道均被覆盖。

[原文](https://claude.com/resources/articles/compliance-api-cowork-and-claude-code)
