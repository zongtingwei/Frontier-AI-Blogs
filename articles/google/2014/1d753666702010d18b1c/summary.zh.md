---
article_id: 1d753666702010d18b1c
source_content_hash: f95cdf017916685eda0441fc352d80fbbd78644d6a528ba156c0321d9dcd24af
generated_at: '2026-11-16T12:57:07+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: f95cdf017916685eda04
source_anchor: Now when we detect a suspicious login, users will be prompted to verify
  their identity by entering their phone number
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:57:07+00:00'
  source_content_hash: f95cdf017916685eda0441fc352d80fbbd78644d6a528ba156c0321d9dcd24af
  reading_scope: full_text
---

# 通过身份验证保护账户安全

博客介绍了一项针对可疑登录的账户保护功能：即使攻击者掌握用户名和密码，用户仍可能被要求输入电话号码验证身份；尚未设置电话号码的用户会看到设置入口。已启用两步验证的用户不受此次发布影响；通过 SSO 登录的用户可能看到设置提示，但当时不会接受身份挑战，功能将逐步向 Rapid 和 Scheduled release 域推出。

**阅读价值：**可在检测到可疑登录时增加电话身份核验步骤，帮助管理员和用户降低账户被劫持风险。

**证据与限制：**这是当时的逐步发布说明，验证依赖电话号码；用户可以跳过设置但之后可能再次被要求添加。原文没有提供拦截率、误报率或安全效果数据。

[原文](https://workspaceupdates.googleblog.com/2014/05/identity-verification-to-keep-your.html)
