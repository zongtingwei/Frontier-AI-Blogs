# SAML 域名新增会话时长控制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-04-20

博客介绍，G Suite Business、Enterprise 和 Education 管理员可将 Google 服务的网页会话时长设置扩展到通过 SAML 联邦到其他身份提供商的域名。2018 年 5 月 7 日起，Google 将移除这类域名的基于会话 Cookie；若必须保留浏览器关闭即退出的行为，可配置浏览器退出时删除本地数据或部署 Chrome ephemeral mode。

### 用途

管理员可用明确的会话时长替代不一致的临时 Cookie 行为，并按组织工作流设置安全策略。

### 证据与限制

设置适用于桌面网页会话及部分移动浏览器会话，不影响 Gmail 等原生移动应用；功能仅面向 Business、Enterprise 和 Education 版本。

[原文](https://workspaceupdates.googleblog.com/2018/04/session-length-controls-saml-domains.html)
