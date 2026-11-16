# Google Apps Vault 新 retention 规则设置方式

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-07-06

博客介绍 Google Apps Vault 创建新 retention rule 时新增两种删除范围选择：仅删除覆盖期内已被员工删除的邮件，或即使邮件仍在用户邮箱中也删除。现有规则不受影响；第二种选择可能删除员工希望保留的邮件，若默认保留 365 天且无自定义规则或保留措施，Vault 会删除域中超过一年的所有邮件。

### 用途

帮助管理员在建立新保留策略时明确删除范围，并评估全邮箱删除对合规和业务留存的影响。

### 证据与限制

说明针对 2015 年的 Vault 行为；示例结果依赖没有自定义规则或 holds 等前提，不能据此推断其他配置下的删除范围。

[原文](https://workspaceupdates.googleblog.com/2015/07/changing-how-google-apps-admins-set-new.html)
