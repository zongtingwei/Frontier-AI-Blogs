# Google Cloud Console 与 gcloud CLI 会话时长控制公测

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-09-16

博客介绍当时进入公测的功能：G Suite、GCP 和 Cloud Identity 管理员可为 Cloud Console、gcloud 命令行工具及其他需要 Cloud admin scopes 的应用设置固定会话时长，会话到期后用户须重新认证。设置可按组织单位自定义，位于管理控制台的 Security > Google Cloud session control (Beta)，默认关闭。

### 用途

管理员可用固定时长强制重新认证，降低设备被未授权访问后敏感数据泄露的风险；还可选择预定义或自定义时长，并要求密码或安全密钥重新认证。

### 证据与限制

仅限管理员配置；会话控制为固定时长而非基于活动（不支持空闲检测）；使用第三方 SAML 身份提供方时，若 IdP 会话仍有效，用户可能被透明重新认证而不会被再次询问凭据；受影响的移动应用可能无法正常工作；当时预计推出至 2019 年 10 月 11 日完成。

[原文](https://workspaceupdates.googleblog.com/2019/09/session-length-for-google-cloud-console-login.html)
