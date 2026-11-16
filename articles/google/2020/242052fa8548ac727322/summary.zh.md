---
article_id: 242052fa8548ac727322
source_content_hash: 234f16c7544ef9cb51a935194a4f9c33422c240e0e6a73755e60bb3fa24451d0
generated_at: '2026-11-16T12:48:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 234f16c7544ef9cb51a9
source_anchor: Dynamic groups let you create a group with membership that is automatically
  kept up to date
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:48:24+00:00'
  source_content_hash: 234f16c7544ef9cb51a935194a4f9c33422c240e0e6a73755e60bb3fa24451d0
  reading_scope: full_text
---

# Dynamic groups 自动管理群组成员

Dynamic groups 开放测试版允许管理员根据一个或多个用户属性创建群组，并通过成员查询自动更新成员资格。属性可包括地址、位置、组织和关系；群组可像普通 Google Groups 一样用于邮件分发和访问控制列表管理。

**阅读价值：**可自动维护办公地点或职能群组，减少手工增删成员造成的错误和管理负担，并让访问控制和通信名单随用户属性变化而更新。

**证据与限制：**博客明确说明当时不能用 dynamic groups 管理 context-aware access policies，相关能力计划后续增加。该测试版仅面向具有 group create 和 user read 权限的 G Suite Enterprise、G Suite Enterprise for Education 及 Cloud Identity Premium 客户。

[原文](https://workspaceupdates.googleblog.com/2020/09/dynamic-groups-automatic-membership-google.html)
