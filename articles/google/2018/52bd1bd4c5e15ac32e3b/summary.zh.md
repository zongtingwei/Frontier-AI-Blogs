---
article_id: 52bd1bd4c5e15ac32e3b
source_content_hash: 5bc70d45c0551616c5c3abe81cfd6b299cd45f9cd597c900f122ce9f792e4677
generated_at: '2026-11-16T12:43:13+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 5bc70d45c0551616c5c3
source_anchor: brought to a new screen on accounts.google.com to confirm their identity
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:13+00:00'
  source_content_hash: 5bc70d45c0551616c5c3abe81cfd6b299cd45f9cd597c900f122ce9f792e4677
  reading_scope: full_text
---

# 2018年5月7日起 Chrome 推出更安全的 SAML 登录流程

博客介绍自2018年5月7日起，使用 SAML 登录 G Suite 的用户在 Chrome 中完成身份提供商网站登录后，会被引导至 accounts.google.com 的确认页面。该页面旨在防止攻击者通过钓鱼链接让用户在无交互情况下被静默登录到攻击者控制的 Google 账户，每个账户每设备仅显示一次。

**阅读价值：**组织可了解新确认界面的安全目的、显示频率、以及通过 X-GoogApps-AllowedDomains HTTP 头或 AllowedDomainsForApps 组策略对特定受信任域名禁用该界面的方法，提前做好变更管理。

**证据与限制：**直接登录 G Suite、以 G Suite 或 Cloud Identity 为身份提供商的用户不受影响，Chrome OS 设备上也不显示该页面；属于扩展推送，功能可见可能超过15天。

[原文](https://workspaceupdates.googleblog.com/2018/04/more-secure-sign-in-chrome.html)
