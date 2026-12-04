---
article_id: 302591b404da69a4fd79
source_content_hash: 13e43ef892f0277527aad00988e67af7050017135fe3b1d50caa409ba4d296e8
generated_at: '2026-12-04T12:16:09+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 13e43ef892f0277527aa
source_anchor: Claude can now download a file attached to one of your emails
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:09+00:00'
  source_content_hash: 13e43ef892f0277527aad00988e67af7050017135fe3b1d50caa409ba4d296e8
  reading_scope: full_text
---

# Claude 通过 Gmail 连接器处理邮件附件

博客介绍，Claude 当时可通过 Gmail 连接器下载并阅读或处理邮件中的 PDF、Office 文件等附件，适用于 Pro、Max、Ultra、Team 和 Enterprise 套餐。用户需在 Connectors 页面连接 Gmail 后询问附件，并在聊天中开启代码执行和文件创建；Team 与 Enterprise 组织还须由 Owner 或 Primary Owner 先启用连接器。

**阅读价值：**为需要直接分析邮件附件的用户提供套餐范围、连接步骤和权限要求，可省去手动下载后再上传的流程。

**证据与限制：**该功能并非对所有组织开放；组织若将读取邮件设为需要批准或直接阻止，也无法打开附件。博客仅说明功能与条件，未提供处理效果评测。

[原文](https://claude.com/changelog/claude-reads-gmail-attachments)
