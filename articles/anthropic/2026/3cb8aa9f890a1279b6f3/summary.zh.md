---
article_id: 3cb8aa9f890a1279b6f3
source_content_hash: e821f00b1c92c771d14a7f6c086f30267875fdad10244c114fdb7f27acd147fa
generated_at: '2026-12-12T02:42:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e821f00b1c92c771d14a
source_anchor: idle chat, Cowork, and Code sessions permanently deleted from people's
  devices
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-12T02:42:07+00:00'
  source_content_hash: e821f00b1c92c771d14a7f6c086f30267875fdad10244c114fdb7f27acd147fa
  reading_scope: full_text
---

# Claude Desktop 第三方部署支持自动删除空闲会话

博客介绍 Claude Desktop 第三方（3P）部署新增会话保留功能：管理员可设置 chatSessionRetentionDays、coworkSessionRetentionDays 或 codeSessionRetentionDays，指定空闲的聊天、Cowork 和 Code 会话在若干天后从用户设备上连同相关文件永久删除。未设置的会话类型不启用自动删除。

**阅读价值：**管理员可据此为第三方部署的 Claude Desktop 配置本地会话数据的保留期限，减少设备上残留的会话记录和文件，满足数据清理或合规需求。

**证据与限制：**该功能仅适用于通过组织自行配置推理提供商的第三方部署版本，不覆盖其他 Claude Desktop 使用方式；具体行为细节需参考官方文档。

[原文](https://claude.com/changelog/desktop-3p-session-retention)
