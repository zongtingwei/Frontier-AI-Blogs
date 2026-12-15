---
article_id: bd4deb6626943d4e76a4
source_content_hash: 8809e02640476e59b528fcbd71b14c380ac91075cb54fe38381b7a94984ff6b3
generated_at: '2026-12-15T03:52:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 8809e02640476e59b528
source_anchor: which sends model inference through a provider your organization configures
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-15T03:52:10+00:00'
  source_content_hash: 8809e02640476e59b528fcbd71b14c380ac91075cb54fe38381b7a94984ff6b3
  reading_scope: full_text
---

# Claude Desktop 第三方推理版扩展 Microsoft 365 连接

博客介绍，Claude Desktop on third-party (3P) 当时可通过内置 Microsoft 365 connector 使用 SharePoint 列表和 HTML 页面、OneNote 与共享链接，并在人员搜索中查找同事联系方式；该版本将模型推理路由至组织配置的服务商。管理员通过 connector 的 scope 设置控制功能，SharePoint 列表或页面被更改、发布前默认要求确认。启用 OneNote 还须组织内每台电脑安装桌面版 19.9903.0，再由管理员添加新权限。

**阅读价值：**为第三方推理部署的连接器配置提供功能清单、scope 权限控制、变更确认机制和 OneNote 的版本前置条件。

**证据与限制：**范围仅限第三方推理版 Claude Desktop，功能由管理员授权；OneNote 有全组织客户端版本要求，博客未提供实际集成效果测试。

[原文](https://claude.com/changelog/desktop-sharepoint-onenote)
