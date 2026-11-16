---
article_id: 6788fcf1fcf5341400ba
source_content_hash: 6bafc4f7ec9c64294bff4e6ef9e6b20636291ef2943557bef98167c81d66236b
generated_at: '2026-11-16T11:47:30+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6bafc4f7ec9c64294bff
source_anchor: Google will evaluate the session attempting the action, and if it’s
  deemed risky, it will be challenged
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:47:30+00:00'
  source_content_hash: 6bafc4f7ec9c64294bff4e6ef9e6b20636291ef2943557bef98167c81d66236b
  reading_scope: full_text
---

# Google Workspace 敏感账户操作加强验证

博客介绍对高风险账户操作增加“Verify it’s You”挑战。Google 会评估执行操作的会话，若判定有风险，用户需通过两步验证代码等受信任的第二因素确认；挑战尝试会记录为审计事件，便于管理员调查。

**阅读价值：**该机制可在账户被劫持后阻止敏感设置被修改，并为管理员提供后续审计线索。管理员还可在 Users > UserName > Security 中临时关闭登录挑战十分钟。

**证据与限制：**功能仅支持以 Google 作为身份提供方且在 Google 产品内执行的操作，不支持 SAML 用户。临时关闭挑战应仅在可信联系用户身份后使用；博客说明属于当时的发布范围。

[原文](https://workspaceupdates.googleblog.com/2022/08/stronger-protection-for-sensitive-account-actions.html)
