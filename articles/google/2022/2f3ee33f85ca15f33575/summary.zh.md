---
article_id: 2f3ee33f85ca15f33575
source_content_hash: f944263ae8a2dedb4396d1b5738a29ec2a49c045ece0fadb50619dc7983858d7
generated_at: '2026-11-16T11:51:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f944263ae8a2dedb4396
source_anchor: We’re launching a beta for a new Directory Sync solution which can
  make it quicker and easier
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:51+00:00'
  source_content_hash: f944263ae8a2dedb4396d1b5738a29ec2a49c045ece0fadb50619dc7983858d7
  reading_scope: full_text
---

# Directory Sync beta：云端同步用户与群组

Google 推出Directory Sync beta，用于将Microsoft Active Directory的用户和群组数据同步到Google Cloud目录。该方案为云端持续循环运行，集成Admin console报告，支持多个Active Directory来源，并减少本地同步软件和排除规则需求。beta初期仅支持Active Directory的用户、群组及有限属性。

**阅读价值：**适合希望采用云端方式同步目录、减少本地硬件和部署维护的管理员，也可用于集中筛选、搜索和设置同步报告提醒。

**证据与限制：**初始beta仅支持Active Directory用户和群组同步，属性范围有限；其他属性、OU映射和更多数据类型属于未来计划。若LDAP服务器在本地或Google Cloud之外，需通过Cloud VPN或Cloud Interconnect连接。

[原文](https://workspaceupdates.googleblog.com/2022/01/directory-sync-beta.html)
