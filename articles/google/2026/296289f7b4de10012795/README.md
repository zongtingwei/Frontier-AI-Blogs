# Drive API 客户端加密批量导入正式发布

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-05-04

博客宣布，通过Drive API进行客户端加密批量导入的功能从测试版转为正式发布，支持将云端及本地来源的敏感文件迁入Google Workspace。内容在导入前使用客户管理的密钥加密，旨在让迁移及文档生命周期保持客户端加密模式；官方提供可按需求修改的通用示例代码。当时功能默认开启，但仍需管理员或授权用户调用API，Drive没有对应的终端用户设置。

### 用途

可作为迁出旧有第三方存储的技术参考，帮助设计先加密再导入的批量文件迁移流程。

### 证据与限制

适用于使用客户端加密的Enterprise Plus、Education Standard/Plus及Frontline Plus客户。原文未提供迁移吞吐量、文件兼容性或实际部署效果的测试数据。

[原文](https://workspaceupdates.googleblog.com/2026/05/now-generally-available-bulk-import-using-client-side-encryption-and-the-Drive-API.html)
