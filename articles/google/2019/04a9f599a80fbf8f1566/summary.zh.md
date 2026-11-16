---
article_id: 04a9f599a80fbf8f1566
source_content_hash: a1b93609b6871b70597d71554a69c4e3d666e43aa05a107696599827c84d51a2
generated_at: '2026-11-16T11:27:41+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: a1b93609b6871b70597d
source_anchor: We built Password Checkup so that no one, including Google, can learn
  your account details.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:40+00:00'
  source_content_hash: a1b93609b6871b70597d71554a69c4e3d666e43aa05a107696599827c84d51a2
  reading_scope: full_text
---

# Google 推出泄露密码检查与跨账号安全事件共享

博客介绍当时推出的 Password Checkup Chrome 扩展：将登录凭据与超过40亿条已知泄露凭据进行检测，命中后提醒修改密码，并称采用与 Google 及 Stanford 密码学研究人员共同开发的隐私保护技术。另一项 Cross Account Protection 向已接入且用户通过 Google 登录的应用共享有限安全事件信息，帮助处理账号劫持等风险；当时 Firebase 和 Google Cloud Identity for Customers & Partners 默认包含该功能。

**阅读价值：**可用于理解泄露凭据告警与跨服务安全事件通知这两种机制，并参考隐私保护检测、最小化事件共享和第三方接入条件。

**证据与限制：**扩展当时为首个版本，检测范围依赖已知泄露凭据；跨账号保护需要应用接入。正文没有展开密码学实现或独立评测，其中风险降低十倍的表述针对既有 Google 账号密码重置措施，并非新扩展的效果。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/google-password-checkup-cross-account-protection)
