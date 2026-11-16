# Gmail 支持用户自行管理客户端加密硬件密钥证书

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-30

博客介绍 Gmail 新增硬件密钥证书管理功能，持有 PIV/CAC 智能卡等硬件密钥的用户可在设置中直接管理数字签名和加密证书，无需再由管理员代为上传加密密钥。管理员仍须先在用户设备上启用并安装 Workspace Hardware Keys 应用；官方说明客户端加密使邮件正文和附件对 Google 服务器不可解读，密钥及访问密钥所用的身份服务由用户方控制。

### 用途

可据此调整硬件密钥部署与证书配置流程，在完成设备端准备后让用户自行维护证书，减少管理员代办环节。

### 证据与限制

当时仅面向具备 Assured Controls 和 Assured Controls Plus 的 Google Workspace Enterprise Plus 客户；用户自行配置仍依赖管理员预先部署应用，文章未提供独立安全测试结果。

[原文](https://workspaceupdates.googleblog.com/2025/06/hardware-key-certificate-management-for-client-side-encryption-in-gmail.html)
