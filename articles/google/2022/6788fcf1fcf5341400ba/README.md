# Google Workspace 敏感账户操作加强验证

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-08-09

博客介绍对高风险账户操作增加“Verify it’s You”挑战。Google 会评估执行操作的会话，若判定有风险，用户需通过两步验证代码等受信任的第二因素确认；挑战尝试会记录为审计事件，便于管理员调查。

### 用途

该机制可在账户被劫持后阻止敏感设置被修改，并为管理员提供后续审计线索。管理员还可在 Users > UserName > Security 中临时关闭登录挑战十分钟。

### 证据与限制

功能仅支持以 Google 作为身份提供方且在 Google 产品内执行的操作，不支持 SAML 用户。临时关闭挑战应仅在可信联系用户身份后使用；博客说明属于当时的发布范围。

[原文](https://workspaceupdates.googleblog.com/2022/08/stronger-protection-for-sensitive-account-actions.html)
