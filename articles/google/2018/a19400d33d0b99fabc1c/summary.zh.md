---
article_id: a19400d33d0b99fabc1c
source_content_hash: 1803360878238cae7528194360f1a7b68e02ed30accaee45be5f43b2cca560c8
generated_at: '2026-11-16T13:13:31+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1803360878238cae7528
source_anchor: When auto-provisioning is enabled for a supported third-party application,
  any users created, modified, or deleted in G Suite are automatically added
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:13:31+00:00'
  source_content_hash: 1803360878238cae7528194360f1a7b68e02ed30accaee45be5f43b2cca560c8
  reading_scope: full_text
---

# 四个新应用支持自动配置用户

G Suite 为 Kudos、15Five、Rollbar 和 Honey 新增用户自动配置支持。启用后，在 G Suite 中创建、修改或删除用户会同步在受支持的第三方应用中添加、编辑或删除对应用户，从而减少跨多个 SaaS 应用维护账号的管理工作。Education、Business 和 Enterprise 版本可为所有受支持应用启用自动配置；Basic、Government 和 Nonprofit 版本最多可配置三个应用。

**阅读价值：**适合管理员把员工入职、变更和离职流程同步到多个第三方 SaaS，降低重复账号维护成本。

**证据与限制：**功能仅适用于支持列表中的应用，且不同 G Suite 版本有应用数量限制。博客未说明同步延迟、失败处理或各应用的具体配置差异；发布采用渐进式 rollout，最多可能需要 15 天。

[原文](https://workspaceupdates.googleblog.com/2018/03/automatically-provision-users-with-four.html)
