---
article_id: a548de373c4d0e0e353c
source_content_hash: ccabcfa78621838591be3ded406029283c53cadf943bd93d2930377805320390
generated_at: '2026-11-16T12:49:03+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: ccabcfa78621838591be
source_anchor: We’re making two updates to the Admin console
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:49:02+00:00'
  source_content_hash: ccabcfa78621838591be3ded406029283c53cadf943bd93d2930377805320390
  reading_scope: full_text
---

# Admin console 更新 2SV 与 SAML SSO 控制

博客介绍了新的 2-Step Verification 设置区域，支持按组织单位控制 2SV 注册，并通过界面降低管理员在未注册时强制执行 2SV 而被锁定的风险。SAML 应用的单点登录设置也被集中到独立安全区域，功能保持不变，但证书管理和 IdP 元数据下载流程更简洁；更新当时面向所有 G Suite 和 Cloud Identity 客户。

**阅读价值：**管理员可按组织单位部署 2SV 注册策略，使用例外群组处理特殊用户，并在独立区域管理 SAML 证书和 IdP 元数据。

**证据与限制：**博客说明 SAML 功能本身没有变化；2SV 按组织单位的初始状态取决于发布前全域设置，内容未提供实际安全效果或锁定事件减少的测量。

[原文](https://workspaceupdates.googleblog.com/2020/05/new-admin-controls-2-step-verification-SSO-SAML.html)
