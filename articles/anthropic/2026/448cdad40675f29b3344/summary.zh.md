---
article_id: 448cdad40675f29b3344
source_content_hash: c1cc9464fe995f4aa44042e3973c518753cf339cfac3b75dbfece3db94a06de6
generated_at: '2026-12-04T12:17:21+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: c1cc9464fe995f4aa440
source_anchor: The Microsoft 365 connector can now write, not just read and search.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:20+00:00'
  source_content_hash: c1cc9464fe995f4aa44042e3973c518753cf339cfac3b75dbfece3db94a06de6
  reading_scope: full_text
---

# Microsoft 365 连接器新增写入与操作工具

博客介绍，Microsoft 365 连接器当时除读取和搜索外，启用写入工具后还可让 Claude 草拟、发送和整理邮件，管理日历事件，修改邮箱设置，并在 OneDrive 和 SharePoint 中创建或更新文件。原有读取和搜索功能不变，Teams 仍为只读；启用前须由 Microsoft Entra 管理员同意更新后的权限集，再由组织管理员开启工具。

**阅读价值：**适合评估把邮件、日程、邮箱配置及云端文件维护纳入 Claude 工作流，同时明确组织级授权和启用步骤。

**证据与限制：**写入能力需两项管理员批准，Teams 不支持写入；博客未评估自动操作的准确性、安全性或误操作风险。

[原文](https://claude.com/changelog/microsoft-365-connector-write-tools)
