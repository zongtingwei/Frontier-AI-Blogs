---
article_id: f0baeeb3765094f8c676
source_content_hash: 4aac41e55c9d50cb16a562ba346e6dd183323fb8c8a0fe195dc20bb880f6e7d6
generated_at: '2026-12-11T03:01:04+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4aac41e55c9d50cb16a5
source_anchor: The connector lives on your account, so your Claude Code configuration
  stays the same
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-11T03:01:04+00:00'
  source_content_hash: 4aac41e55c9d50cb16a562ba346e6dd183323fb8c8a0fe195dc20bb880f6e7d6
  reading_scope: full_text
---

# 从终端为账户添加远程 MCP 连接器

博客当时介绍，用户可运行 claude mcp add --web，提供名称和远程 MCP 服务器的 https:// 地址，将其添加为 claude.ai 账户连接器；Claude Code 通常会打开浏览器或输出链接以完成操作。连接器归属于账户，无需改变 Claude Code 配置，并可在 claude.ai 和 Claude Code 中使用。

**阅读价值：**让用户从终端发起连接器配置，并复用账户级连接器，减少两处产品的重复设置。

**证据与限制：**--web 当时仅面向符合条件的设置中、以 claude.ai 登录的 Pro、Max、Ultra、Team 和 Enterprise 用户；Team 与 Enterprise 用户只能连接组织已添加的服务器，其他服务器需由 Owner 添加。

[原文](https://claude.com/changelog/add-connectors-from-your-terminal)
