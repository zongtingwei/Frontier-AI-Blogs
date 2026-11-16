---
article_id: 58e60a7fa8ef590d3789
source_content_hash: 1c8a312b1fbe4a13de79e459fa40d0620d619b1b5c8080c2739c2a459b4f43b9
generated_at: '2026-11-16T11:31:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1c8a312b1fbe4a13de79
source_anchor: DBSC reduces the risk of session theft and makes it meaningfully more
  difficult
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:31:48+00:00'
  source_content_hash: 1c8a312b1fbe4a13de79e459fa40d0620d619b1b5c8080c2739c2a459b4f43b9
  reading_scope: full_text
---

# Windows Chrome 的 DBSC 正式推出，降低会话 Cookie 被盗用风险

博客宣布 Windows Chrome 的 Device Bound Session Credentials（DBSC）从测试转为正式可用，通过将会话 Cookie 绑定到用户认证设备，加强登录后的安全，降低被盗 Cookie 遭利用的风险。Workspace 默认启用且管理员无法关闭，用户无设置项；管理员可结合情境感知访问，并在安全调查工具中查看绑定事件日志。公告称2026年5月25日起逐步推出，最长60天可见。

**阅读价值：**可供安全管理员了解登录后会话保护的部署变化，并利用审计日志监控 DBSC 绑定事件，评估与情境感知访问配合的方式。

**证据与限制：**公告针对 Windows 上的 Chrome，列出的适用用户包括所有 Workspace 客户、Workspace Individual 订阅者及个人 Google 账号用户。原文仅称降低会话盗用风险，未给出量化测试，也未保证能阻止所有恶意软件攻击或账号接管。

[原文](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html)
