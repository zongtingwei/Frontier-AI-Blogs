---
article_id: 87c43a1562b3550375dd
source_content_hash: 992bd23fde098dc79e3cdd8f53ade42f8250393e09120a1659dd5ec15e6c940f
generated_at: '2026-11-16T12:43:58+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 992bd23fde098dc79e3c
source_anchor: SMS text message verifications and one-time codes are more susceptible
  to phishing attempts by attackers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:57+00:00'
  source_content_hash: 992bd23fde098dc79e3cdd8f53ade42f8250393e09120a1659dd5ec15e6c940f
  reading_scope: full_text
---

# SMS 两步验证用户将收到改用 Google prompt 的邀请

博客介绍2017年2月改版的 Google prompt 通过加密连接提供 2-SV 并实时显示登录尝试的安全信息。自次周起，使用短信 2-SV 的用户登录时会收到试用 Google prompt 的邀请，可预览新流程后选择保留或退出；用户退出后6个月会再次收到切换通知。博客说明短信验证码更易被钓鱼攻击，而 prompt 依赖设备认证并可执行移动设备政策。

**阅读价值：**管理员可了解该推广行为，提前向用户说明变更，评估是否改用 prompt 或对 Enterprise 版域强制使用安全密钥。

**证据与限制：**仅影响短信 2-SV 用户，安全密钥用户不受影响；使用 prompt 需数据连接，iOS 用户需安装 Google Search 应用；为当时发布说明。

[原文](https://workspaceupdates.googleblog.com/2017/07/better-experience-for-sms-2-step-verification.html)
