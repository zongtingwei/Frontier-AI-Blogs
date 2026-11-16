# Google Cloud Console 与 gcloud CLI 会话时长控制正式可用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-10-18

博客介绍2019年发布的 beta 功能正式可用：Google Workspace、GCP 和 Cloud Identity 管理员可为 GCP Cloud Console、gcloud 命令行工具及其他需 Cloud admin scopes 的应用设置固定会话时长，会话过期后用户需重新登录。该功能默认关闭，可在 OU 级别于 Admin console > Security > Google Cloud session control 中启用。

### 用途

管理员可据此缩短敏感云管理入口的重认证周期，降低设备被未授权访问后数据泄露的风险。

### 证据与限制

博客表述为当时（2021年10月18日起分批上线）的可用性；功能默认关闭，需管理员主动启用，且仅覆盖需 Cloud admin scopes 的应用。

[原文](https://workspaceupdates.googleblog.com/2021/10/session-length-for-google-cloud-console-login-generally-available.html)
