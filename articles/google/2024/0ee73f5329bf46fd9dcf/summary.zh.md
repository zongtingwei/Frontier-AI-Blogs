---
article_id: 0ee73f5329bf46fd9dcf
source_content_hash: d8f9bc7f2bd08a9b977f50780aeb1855f1000e015dca2ae9e21a761c6194e8cd
generated_at: '2026-11-16T12:42:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d8f9bc7f2bd08a9b977f
source_anchor: Admins can now label a [Google Group](https://support.google.com/a/answer/33329?hl=en)
  as “Locked,”
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:05+00:00'
  source_content_hash: d8f9bc7f2bd08a9b977f50780aeb1855f1000e015dca2ae9e21a761c6194e8cd
  reading_scope: full_text
---

# Google Groups 开放测试版新增“锁定”功能，防止敏感更改

博客介绍管理员可将 Google Group 标记为“Locked（锁定）”，大幅限制对群组属性（如名称和邮箱地址）和成员资格的更改。此功能适合从外部来源同步群组的管理员，防止更改导致与 Entra ID 等第三方工具不同步。群组锁定后，仅超级管理员、群组管理员及含“Locked Groups”条件的群组编辑者可修改名称、描述、邮箱、别名、标签、成员、成员角色、删除群组等；发帖权限、成员可见性等访问与内容审核设置不受影响。功能于2024年12月10日起渐进推送，开放测试版无需额外注册。

**阅读价值：**管理员可用锁定功能保护与外部身份系统同步的群组或敏感群组，避免手动改动造成数据不一致，并可通过 Cloud Identity Groups API（测试版）管理锁定群组。

**证据与限制：**该功能仅面向 Enterprise Standard 和 Plus、Enterprise Essentials Plus、Education Standard 和 Plus 及 Cloud Identity Premium 客户；锁定不影响访问和内容审核设置，也不阻止因现有成员到期导致的成员移除。

[原文](https://workspaceupdates.googleblog.com/2024/12/locked-groups-open-beta.html)
