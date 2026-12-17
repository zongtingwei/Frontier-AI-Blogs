---
article_id: 8ea281e59384e48dc265
source_content_hash: 8c4a9a76246db8ba393da404e2312d034e6505466e183d41ee06b3c99f92ac80
generated_at: '2026-12-17T05:36:43+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8c4a9a76246db8ba393d
source_anchor: MCP tunnels are now generally available on Claude Enterprise, so you
  can connect
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:36:43+00:00'
  source_content_hash: 8c4a9a76246db8ba393da404e2312d034e6505466e183d41ee06b3c99f92ac80
  reading_scope: full_text
---

# Claude Enterprise 的 MCP tunnels 正式可用

Claude Enterprise 当时正式提供 MCP tunnels，可连接私有网络内的 MCP 服务器而无需开放入站防火墙端口，获取权限需联系 Anthropic 客户团队。基础设施团队在网络内运行隧道软件，成员再将这些服务器用作自定义连接器。

**阅读价值：**企业可在不新增入站端口的情况下，把内部工具和数据服务接入 Claude，并由基础设施团队部署隧道。

**证据与限制：**HIPAA-ready 组织不可用；research preview 隧道虽可继续运行，但不会自动迁移，正式版访问还需联系客户团队。

[原文](https://claude.com/changelog/mcp-tunnels-is-generally-available)
