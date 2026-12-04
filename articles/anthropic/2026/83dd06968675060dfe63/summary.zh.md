---
article_id: 83dd06968675060dfe63
source_content_hash: 3812eed37317bd369d0136819bb54283d8119f44505d944d49676cacf02f32fe
generated_at: '2026-12-04T12:16:56+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 3812eed37317bd369d01
source_anchor: provides HTTP or SSE servers using the same entry shape
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:55+00:00'
  source_content_hash: 3812eed37317bd369d0136819bb54283d8119f44505d944d49676cacf02f32fe
  reading_scope: full_text
---

# 组织可统一配置 Claude Code 的 MCP 服务器

博客介绍，组织可通过 `managedMcpServers` 托管设置，让所有 Claude Code 用户从一开始使用相同的 MCP 服务器。它支持 HTTP 或 SSE 服务器，条目格式与 `.mcp.json` 相同，但指定运行命令的条目会被跳过。`allowedMcpServers` 只管用户自行添加的服务器；若要禁用某台托管服务器，应使用 `deniedMcpServers`。

**阅读价值：**便于统一分发团队工具连接，并明确区分组织托管、用户自加和明确拒绝的服务器配置。

**证据与限制：**不支持以命令方式定义的条目；简介未给出完整配置示例、部署流程或用户本地覆盖行为。

[原文](https://claude.com/changelog/claude-code-managed-mcp-servers)
