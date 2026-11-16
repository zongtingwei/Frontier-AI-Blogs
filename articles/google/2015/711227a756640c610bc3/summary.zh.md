---
article_id: 711227a756640c610bc3
source_content_hash: c8373c01ffa7ab01edc27c8e626ccc030b65fcc8d87b812ae505b7f2866dd13a
generated_at: '2026-11-16T12:55:50+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: c8373c01ffa7ab01edc2
source_anchor: giving Google Apps admins increased control over user security by allowing
  them to block access
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:55:50+00:00'
  source_content_hash: c8373c01ffa7ab01edc27c8e626ccc030b65fcc8d87b812ae505b7f2866dd13a
  reading_scope: full_text
---

# 管理控制台新增屏蔽安全性较低应用的选项

博客宣布 Google Apps 管理员可在管理控制台（Security > Basic Settings > Less Secure Apps Access）屏蔽使用明文密码认证的应用，可针对整个域或特定组织部门随时更改。现有客户默认允许访问；屏蔽后用户“我的账号”页面不再显示相关选项，访问时收到错误信息。博客同时提醒：屏蔽后 Google Sync/ActiveSync 将失效，应用专用密码（ASP）对启用两步验证的用户也会停止工作。

**阅读价值：**管理员可评估屏蔽“较不安全应用”对域内邮件客户端和设备同步的影响，并在迁移到 OAuth 2.0 前规划对 Windows Phone、iOS 原生邮件等依赖方用户的过渡安排。

**证据与限制：**这是渐进式发布，官方建议等待两周使更改完全生效；屏蔽设置会连带禁用 Google Sync/ActiveSync 和 2SV 用户的 ASP，需提前评估。内容反映 2015 年产品状态。

[原文](https://workspaceupdates.googleblog.com/2015/09/block-access-to-less-secure_15.html)
