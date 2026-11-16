---
article_id: 254c5918a8f3b2548e06
source_content_hash: 400c2a3af1ef0aed8fb24874de93b5f172649b6a11d07bc753078496526dfc45
generated_at: '2026-11-16T12:53:05+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 400c2a3af1ef0aed8fb2
source_anchor: making Google prompt the first choice when users turn on 2SV
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:04+00:00'
  source_content_hash: 400c2a3af1ef0aed8fb24874de93b5f172649b6a11d07bc753078496526dfc45
  reading_scope: full_text
---

# 将 Google Prompt 设为两步验证首选方式

博客介绍 Google Prompt 成为用户启用两步验证时的首个选项，取代短信作为默认首选；用户仍可设置短信、Google Authenticator 或备用验证码作为替代步骤。该变化只影响尚未设置两步验证的用户，已有设置不变；没有兼容手机的用户会被提示使用短信。

**阅读价值：**适合管理员引导新用户采用手机提示完成两步验证，并保留短信、验证器或备用验证码作为备选。

**证据与限制：**Google Prompt 需要数据连接；iOS 用户需安装 Google app；启用 Security Keys 的账户当时无法使用 Google Prompt。博客称该功能向所有 G Suite 版本逐步发布，现有两步验证设置不受影响。

[原文](https://workspaceupdates.googleblog.com/2017/10/making-google-prompt-primary-choice-for-2sv.html)
