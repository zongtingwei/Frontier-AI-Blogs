# 2018年5月7日起 Chrome 推出更安全的 SAML 登录流程

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-04-25

博客介绍自2018年5月7日起，使用 SAML 登录 G Suite 的用户在 Chrome 中完成身份提供商网站登录后，会被引导至 accounts.google.com 的确认页面。该页面旨在防止攻击者通过钓鱼链接让用户在无交互情况下被静默登录到攻击者控制的 Google 账户，每个账户每设备仅显示一次。

### 用途

组织可了解新确认界面的安全目的、显示频率、以及通过 X-GoogApps-AllowedDomains HTTP 头或 AllowedDomainsForApps 组策略对特定受信任域名禁用该界面的方法，提前做好变更管理。

### 证据与限制

直接登录 G Suite、以 G Suite 或 Cloud Identity 为身份提供商的用户不受影响，Chrome OS 设备上也不显示该页面；属于扩展推送，功能可见可能超过15天。

[原文](https://workspaceupdates.googleblog.com/2018/04/more-secure-sign-in-chrome.html)
