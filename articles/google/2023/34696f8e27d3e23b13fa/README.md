# Gmail 客户端加密改进收件人和附件识别

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-06-30

Gmail 客户端加密新增两项提示：无法接收加密邮件的收件人会显示为红色标签，移除这些收件人后才能发送；收到加密邮件时，Gmail 会检查附件是否属于被拦截的文件类型，若属于则显示警告并禁止下载。

### 用途

用户在撰写加密邮件时可以更早发现不兼容收件人，减少发送失败；收件人可在下载前识别被 Gmail 判定为可能传播病毒的附件类型。管理员可据此指导组织配置和用户操作。

### 证据与限制

功能需要管理员启用客户端加密，并仅适用于 Enterprise Plus、Education Plus 和 Education Standard。博客说明的是 Gmail 的文件类型拦截和兼容性提示，不代表对附件安全性或恶意程度进行了完整判断；该功能从 2023 年 6 月 30 日起逐步推出。

[原文](https://workspaceupdates.googleblog.com/2023/06/improvements-for-client-side-encryption.html)
