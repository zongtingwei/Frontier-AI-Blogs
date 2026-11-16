# 简化 Workspace 用户添加两步验证方法

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-05-06

博客介绍了新的两步验证（2SV）设置流程：用户可在启用 2SV 前添加 Google Authenticator 或硬件安全密钥。硬件密钥可注册 FIDO1 凭据或创建需要 PIN 本地验证的 FIDO2 通行密钥；用户关闭账户中的 2SV 后，已登记的第二验证步骤不会自动删除，但管理员从 Admin console 或 Admin SDK 关闭时仍会删除。

### 用途

管理员可据此调整 2SV 推行和离职流程，用户也能提前配置验证器或安全密钥，减少启用步骤。

### 证据与限制

这是 2024 年博客中的产品说明；管理员关闭 2SV 与用户自行关闭 2SV 的处理不同。默认关闭“允许用户使用通行密钥跳过密码登录”时，使用通行密钥仍需密码。

[原文](https://workspaceupdates.googleblog.com/2024/05/updates-for-configuring-two-step-verification-for-your-google-account.html)
