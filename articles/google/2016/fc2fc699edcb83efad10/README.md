# Apps Script Mail Service 的 Gmail 要求变更

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-03-09

博客说明 Apps Script 中 MailApp.sendEmail 与 GmailApp.sendEmail 的差异，并宣布一项历史要求变更：自2016年9月13日起，免费公共 Google 账号、Google Apps for Education 和 Google Apps Free edition 用户必须拥有 Gmail 访问权限，才能通过 Apps Script Mail Service 发送邮件。代码无需修改，但用户需要开通 Gmail；Education 和 Free edition 域管理员可在管理控制台启用 Gmail。

### 用途

适合维护旧版 Apps Script 邮件自动化，提前确认账户或域是否具备 Gmail 访问权限，避免发送功能因账户配置受影响。

### 证据与限制

这是当时的政策和配置说明，不代表当前产品要求；博客未说明其他 Google Apps 版本或更复杂账户场景的处理方式。

[原文](https://workspaceupdates.googleblog.com/2016/03/change-to-mail-service-in-apps-script.html)
