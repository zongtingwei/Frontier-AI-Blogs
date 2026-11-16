---
article_id: 37cd25b16f3b8100b0a9
source_content_hash: 6be2d0c9be47f5c2608f6bce09e10f2bda3db1b472bcfffec53b41d144709c0a
generated_at: '2026-11-16T12:46:06+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6be2d0c9be47f5c2608f
source_anchor: a verification code is sent to the user’s mobile phone via SMS, voice
  calls, or generated on an application
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:46:04+00:00'
  source_content_hash: 6be2d0c9be47f5c2608f6bce09e10f2bda3db1b472bcfffec53b41d144709c0a
  reading_scope: full_text
---

# Google Apps 免费版推出两步验证

博客介绍当时两步验证向 Google Apps 免费版开放：管理员在控制面板 Advanced Tools 中勾选后，用户登录除密码外还需通过短信、语音电话或 Android、BlackBerry、iPhone 应用获取验证码。用户可标记可信计算机免于重复验证；不支持二次验证的已安装应用（如 Android 手机上的 Gmail、ActiveSync、IMAP 客户端如 Thunderbird）需使用应用专用密码。管理员可随时为用户取消注册，且无法强制所有用户启用；当时仅支持 US English（Next Generation 控制面板），功能分几天逐步推出。

**阅读价值：**管理员可据此了解免费版两步验证的启用方式、应用专用密码的适用场景及取消注册操作。

**证据与限制：**仅限使用 Next generation 控制面板的域；尚未迁移到新账户基础架构的域注册流程可能略有不同；功能当时分批推出，不会立即出现在控制面板。

[原文](https://workspaceupdates.googleblog.com/2011/02/2-step-authentication-now-available-to.html)
