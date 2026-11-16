---
article_id: a6549558a43d399f135e
source_content_hash: b07013f24f6a0393be8474390c08f2618fc0b2bb49a8de3e8aae8fda8ea14d16
generated_at: '2026-11-16T11:39:44+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b07013f24f6a0393be84
source_anchor: Once deployed, users will receive instant notifications on risks to
  applicable DLP policies prior to leaving their inbox
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:39:43+00:00'
  source_content_hash: b07013f24f6a0393be8474390c08f2618fc0b2bb49a8de3e8aae8fda8ea14d16
  reading_scope: full_text
---

# Gmail DLP 改为即时执行并支持警告

博客介绍 Gmail 数据丢失防护开放测试版的同步 DLP：邮件离开收件箱前即检查适用规则并提示风险，而不是发送后才评估。新增“警告”动作允许用户根据风险判断继续发送，邮件离开邮箱后仍会再次异步扫描；管理员还可定制提示信息。

**阅读价值：**适合组织在发送敏感内容前提供即时拦截或提醒，并通过审核、隔离和审计规则细化邮件外发流程。

**证据与限制：**该功能当时仍为面向部分客户的开放测试版，规则和可用版本受 Workspace 版本限制；自动转发、定时发送及非 Gmail 客户端邮件仍依赖离开邮箱后的异步扫描，警告操作也会通知管理员。

[原文](https://workspaceupdates.googleblog.com/2024/10/gmail-data-loss-prevention-enforcement-is-now-instantaneous.html)
