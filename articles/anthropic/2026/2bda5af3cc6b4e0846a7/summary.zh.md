---
article_id: 2bda5af3cc6b4e0846a7
source_content_hash: aa53dfa5e124ea0af5af18c3bf7f3d02b72fdfb78f6d0ca35702f727140c2364
generated_at: '2026-12-16T03:43:42+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: aa53dfa5e124ea0af5af
source_anchor: that entry now turns off Claude's memory outside Code too
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T03:43:42+00:00'
  source_content_hash: aa53dfa5e124ea0af5af18c3bf7f3d02b72fdfb78f6d0ca35702f727140c2364
  reading_scope: full_text
---

# Claude Desktop 第三方版本新增记忆关闭控制

博客介绍，管理员可将 mcp__memory 加入 disabledBuiltinTools，关闭 Claude 在 Code 之外的记忆功能。若该条目此前已用于阻止名为 memory 的 MCP 服务器，它现在也会同时关闭上述记忆功能。

**阅读价值：**用于在受管桌面环境中禁用 Code 之外的记忆，并检查已有工具禁用配置，避免忽略该条目的新增影响。

**证据与限制：**该条目仅适用于 Claude Desktop on third-party (3P) 19.9903.0 及更高版本；博客未说明其他客户端或版本的行为。

[原文](https://claude.com/changelog/desktop-turn-off-memory)
