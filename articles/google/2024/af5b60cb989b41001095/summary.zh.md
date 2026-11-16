---
article_id: af5b60cb989b41001095
source_content_hash: dd7ec9c11d8e6ce0a9b0a0951c9400a647a2b8f1d3a1c7ebf994bd920d2aab32
generated_at: '2026-11-16T11:42:24+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: dd7ec9c11d8e6ce0a9b0
source_anchor: support for inviting external participants, including users without
  a Google account
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:24+00:00'
  source_content_hash: dd7ec9c11d8e6ce0a9b0a0951c9400a647a2b8f1d3a1c7ebf994bd920d2aab32
  reading_scope: full_text
---

# 客户端加密 Google Meet 通话支持外部参会者

Google Meet 客户端加密通话支持邀请外部参会者，包括没有 Google 账户的用户。管理员需开放外部访问并指定身份提供商；外部用户按提供商支持的方式验证身份，且只有直接受邀者可加入。博客将其定位为扩展客户端加密会议的隐私与合规能力。

**阅读价值：**适合使用客户端加密 Meet、又需要与组织外合作方开会的 Enterprise Plus 和 Education Standard/Plus 客户，可据此配置 IdP、KACLS 和访客访问策略。

**证据与限制：**功能当时仅适用于指定 Workspace 版本，管理员必须更新 IdP/KACLS 配置；身份验证方式取决于第三方提供商，博客未给出安全效果或参会规模数据。

[原文](https://workspaceupdates.googleblog.com/2024/04/external-participants-client-side-encrypted-google-meet-calls.html)
