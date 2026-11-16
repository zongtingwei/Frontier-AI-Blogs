---
article_id: 3a84daae9ccf7c7bcd93
source_content_hash: f21bd27b07176321a1bf10917869de792322d9302e2714991ba8ac920b6049c1
generated_at: '2026-11-16T12:44:03+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f21bd27b07176321a1bf
source_anchor: scheduled to take effect on October 5, 2016
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:03+00:00'
  source_content_hash: f21bd27b07176321a1bf10917869de792322d9302e2714991ba8ac920b6049c1
  reading_scope: full_text
---

# OAuth 2.0 令牌随密码修改撤销的安全策略更新

博客更新了此前宣布又暂缓的安全策略：当用户密码被修改时撤销 OAuth 2.0 令牌，初期仅限 mail scopes，排除 Apps Script 令牌，Google Apps Marketplace 安装的应用也不受影响。策略定于2016年10月5日生效，生效后第三方邮件应用（如 Apple Mail、Thunderbird）及含邮件权限的多权限应用和移动邮件应用在密码重置后需重新授权才能恢复同步。官方提醒不应仅依赖改密码保障账户安全。

**阅读价值：**管理员可提前准备：通知使用第三方邮件应用的用户在改密码后需重新授权，并参考官方账户安全检查清单处理疑似失陷账户。

**证据与限制：**初期仅限 mail scopes；移动端第三方邮件应用的行为与 Gmail iOS/Android 应用要求一致；后续新增 scope 会提前通知；并非账户安全的完整方案。

[原文](https://workspaceupdates.googleblog.com/2016/09/update-increased-account-security-via.html)
