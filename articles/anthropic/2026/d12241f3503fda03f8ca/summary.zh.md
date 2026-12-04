---
article_id: d12241f3503fda03f8ca
source_content_hash: edf038a5d41273f48982696b3f66487ecd12dbbbdf5e431461838d62ec6c9c7d
generated_at: '2026-12-04T12:18:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: edf038a5d41273f48982
source_anchor: Claude won't read the content of Microsoft 365 files and email that
  carry them
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T12:18:17+00:00'
  source_content_hash: edf038a5d41273f48982696b3f66487ecd12dbbbdf5e431461838d62ec6c9c7d
  reading_scope: full_text
---

# Claude 按敏感度标签阻止读取 Microsoft 365 文件与邮件

博客介绍 Claude 新增公开测试功能：组织可选定 Microsoft Purview 敏感度标签，Claude 将尽力不读取带有这些标签的 Microsoft 365 文件和邮件。该功能逐步面向 Enterprise 计划推出，需 Owner 在组织设置中连接 Microsoft 租户并逐个添加子标签。标签阻止仅覆盖连接器中的 Word、Excel、PowerPoint、PDF 和 MP4 文件，以及 Word、Excel、PowerPoint、Outlook 插件场景。

**阅读价值：**帮助企业管理员了解如何在 Claude 中配置 Purview 敏感度标签阻止、其开启步骤与适用范围，以及部署前需注意的功能缺口（如不覆盖 Teams、SharePoint 页面，未标记或错标内容可能不被阻止）。

**证据与限制：**功能为尽力而为：依赖文件和邮件自报的标签，未标记或错标内容可能不被阻止；HIPAA-ready 配置等部分组织暂不可用；插件标签列表未加载时 Claude 可能读取被阻止内容；文件名和邮件主题等元数据仍可能显示。该功能是组织自有数据保护控制的补充而非替代。

[原文](https://claude.com/changelog/block-files-and-email-by-sensitivity-label)
