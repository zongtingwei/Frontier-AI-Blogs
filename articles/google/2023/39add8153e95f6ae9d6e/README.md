# Gmail 敏感操作的强化身份验证

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-08-23

博客介绍了 Gmail 对创建、编辑或导入过滤器、添加转发地址以及启用 IMAP 的额外保护。系统会评估执行操作的会话，判定有风险时要求“Verify it’s you”，可通过第二可信因素确认；验证失败或未完成时，受信设备会收到“Critical security alert”。

### 用途

可用于降低邮箱规则、转发和 IMAP 设置被未经授权修改的风险，并帮助管理员理解安全挑战的触发范围。

### 证据与限制

功能仅支持以 Google 作为身份提供方且在 Google 产品内执行的操作，SAML 用户暂不支持。博客记录了 2023 年 9 月 8 日暂停 rollout、9 月 28 日恢复；文中未给出风险判定规则。

[原文](https://workspaceupdates.googleblog.com/2023/08/stronger-protections-for-sensitive-gmail-actions.html)
