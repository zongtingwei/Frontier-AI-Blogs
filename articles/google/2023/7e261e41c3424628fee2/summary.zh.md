---
article_id: 7e261e41c3424628fee2
source_content_hash: 53f7d021e03b7d52e0fdaf08ccfa3955efcaede400ea517bb13f99b1b850777e
generated_at: '2026-11-16T12:45:45+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 53f7d021e03b7d52e0fd
source_anchor: We’re introducing an automated workflow to help reduce the manual effort
  needed to turn unmanaged accounts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:45:45+00:00'
  source_content_hash: 53f7d021e03b7d52e0fdaf08ccfa3955efcaede400ea517bb13f99b1b850777e
  reading_scope: full_text
---

# 用 Conflict Accounts Management 工具处理冲突账号

博客介绍一个自动化流程，用于把使用组织域名注册的未托管个人 Google 账号转为托管账号。管理员可设置自动邀请转移、每日跟进次数、拒绝或不响应后的处理方式，也可选择用托管账号替换未托管账号，或在存在未托管账号时不创建新账号；替换时账号数据不会导入，用户会收到临时账号地址，并需要手动改为所选的 @gmail.com 地址。

**阅读价值：**适用于批量处理企业域名下的个人账号，减少管理员在入职和账号迁移中的手工协调，并按组织策略选择转移、替换或暂停创建。

**证据与限制：**该偏好仅在通过公共 Directory API 且将 resolveConflictAccount 设为 true 配置用户时生效。替换未托管账号不会导入其数据，原邮箱不能继续使用；用户会收到临时账号地址并需手动替换为所选 @gmail.com 地址。

[原文](https://workspaceupdates.googleblog.com/2023/08/conflict-accounts-management-tool.html)
