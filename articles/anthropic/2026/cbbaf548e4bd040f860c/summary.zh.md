---
article_id: cbbaf548e4bd040f860c
source_content_hash: 4263e0b75f193614309f9ba983136c9587ab4fc73ce9851e6487059798a71ba6
generated_at: '2026-12-19T06:29:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4263e0b75f193614309f
source_anchor: You can now save a login so Claude can sign in for you next time.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-19T06:29:39+00:00'
  source_content_hash: 4263e0b75f193614309f9ba983136c9587ab4fc73ce9851e6487059798a71ba6
  reading_scope: full_text
---

# Claude 浏览器任务支持保存登录信息

博客介绍，用户在浏览器任务中登录网站时可选择“Save for next time”，之后由浏览器填写密码，密码字段对 Claude 隐藏。保存的密码默认用 passkey 锁定，每次登录均需批准；设为“Always allow”后，多数情况下无需询问，但 Anthropic 持有加密密钥并能打开密码。该功能当时以 beta 形式在美国 Pro、Max、Ultra 计划逐步推出，适用于网页、Mac、iOS 上 Claude 和 Claude Duet 的云端浏览器（beta）。

**阅读价值：**说明重复登录的自动化方式及两种授权模式的密钥控制差异，便于用户按便利性和密码访问风险选择设置。

**证据与限制：**部分登录信息无法保存，包括许多银行和单点登录服务商；发布时仅限指定美国订阅计划并逐步推出，博客未给出完整支持网站清单。

[原文](https://claude.com/changelog/saved-logins-for-browser-tasks)
