---
article_id: 108066c887b6124b60a7
source_content_hash: d17c370d3124b9bfcd531768754ee81b007fc10d3b88a138b5c2647304f57fc1
generated_at: '2026-11-16T12:53:42+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: d17c370d3124b9bfcd53
source_anchor: we're giving customers the critical control and visibility they expect
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:41+00:00'
  source_content_hash: d17c370d3124b9bfcd531768754ee81b007fc10d3b88a138b5c2647304f57fc1
  reading_scope: full_text
---

# G Suite 发布企业级安全控制与可见性新功能

博客介绍 G Suite 新增的企业级功能：管理员可强制登录仅限持有 Security Key 的用户并管理其部署；将数据丢失防护（DLP，含 OCR 图像识别）从 Gmail 扩展至 Google Drive；支持用户自带证书的 S/MIME 邮件加密；Gmail 日志与 BigQuery 预配置集成，可运行自定义查询和仪表板；以及支持 HP Autonomy、Veritas 等第三方 SMTP 邮件归档方案接入。博客引用 Stripe 对 Security Key enforcement 的使用反馈，并称当时有超过 300 万付费企业使用 G Suite。

**阅读价值：**企业 CTO 和安全团队可了解当时 G Suite Enterprise 版本在身份认证、数据防泄漏、加密和日志分析方面的控制能力。

**证据与限制：**所有新功能仅限 G Suite Enterprise 版本，Education 版不符合升级条件；Stripe 反馈为企业自述，非独立安全评测。

[原文](https://workspaceupdates.googleblog.com/2017/01/g-suite-builds-momentum-with-enterprise.html)
