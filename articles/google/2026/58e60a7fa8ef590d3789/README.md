# Windows Chrome 的 DBSC 正式推出，降低会话 Cookie 被盗用风险

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-28

博客宣布 Windows Chrome 的 Device Bound Session Credentials（DBSC）从测试转为正式可用，通过将会话 Cookie 绑定到用户认证设备，加强登录后的安全，降低被盗 Cookie 遭利用的风险。Workspace 默认启用且管理员无法关闭，用户无设置项；管理员可结合情境感知访问，并在安全调查工具中查看绑定事件日志。公告称2026年5月25日起逐步推出，最长60天可见。

### 用途

可供安全管理员了解登录后会话保护的部署变化，并利用审计日志监控 DBSC 绑定事件，评估与情境感知访问配合的方式。

### 证据与限制

公告针对 Windows 上的 Chrome，列出的适用用户包括所有 Workspace 客户、Workspace Individual 订阅者及个人 Google 账号用户。原文仅称降低会话盗用风险，未给出量化测试，也未保证能阻止所有恶意软件攻击或账号接管。

[原文](https://workspaceupdates.googleblog.com/2026/05/prevent-account-takeovers-with-DBSC-now-generally-available-in-the-Chrome-browser-for-Windows.html)
