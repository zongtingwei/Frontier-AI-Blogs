# G Suite 将关闭低安全性应用（LSA）访问账户

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-12-16

博客介绍 Google 原计划分两阶段限制仅凭用户名和密码访问 G Suite 数据的低安全性应用（LSA）：2020年6月15日后新用户无法首次连接 LSA（涉及 CalDAV、CardDAV、IMAP、Exchange ActiveSync 等协议），2021年2月15日后所有 G Suite 账户关闭 LSA 访问。官方理由是 LSA 无第二认证因素、账户易被劫持，建议改用支持 OAuth 的应用；博客还给出 Outlook、Thunderbird、iOS/MacOS 邮件与日历、CardDAV 通讯录同步及 MDM 配置的具体迁移建议。

### 用途

管理员和开发者可据此规划弃用仅密码访问的应用，参考文中各场景（邮件、日历、通讯录、MDM、扫描仪）的迁移步骤；开发者需将应用更新为 OAuth 2.0。

### 证据与限制

重要：2020年3月30日官方宣布暂停该关闭计划，待后续通知；2023年9月29日更新称将在另一公告中提供最新时间线。故文中阶段日期为原始计划，不代表实际执行时间。

[原文](https://workspaceupdates.googleblog.com/2019/12/less-secure-apps-oauth-google-username-password-incorrect.html)
