# G Suite 限制“较不安全的应用”访问以保护账户

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-07-29

博客宣布2019年10月30日起从管理控制台移除“对所有用户强制允许较不安全应用（LSA）访问”设置（年底前完成移除）。若域当时选中该设置，将自动改为“允许用户自行管理其 LSA 访问”，活跃 LSA 用户的账户级开关默认开启；长期未使用 LSA 的用户该开关会被关闭，可在 myaccount.google.com/lesssecureapps 手动重新开启。原因：LSA 仅靠用户名密码连接，易被劫持，建议改用 OAuth。

### 用途

管理员可了解 LSA 强制访问设置被移除后的默认行为变化及迁移建议，包括改用基于 OAuth 的协议（如 OAuth IMAP）、应用白名单和替代方案列表。

### 证据与限制

发布于2019年，描述的是当时的 G Suite 设置和迁移安排；对无 OAuth 支持的应用，仍需用户自行开启账户级 LSA 设置或联系开发者。

[原文](https://workspaceupdates.googleblog.com/2019/07/limit-access-LSA.html)
