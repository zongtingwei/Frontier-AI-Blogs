# 将 DLP 与 Context-Aware Access 结合限制文件下载、打印和复制

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-07-31

Google Workspace 管理员可以把 Data Loss Prevention（DLP）规则与 Context-Aware Access 条件结合，用于按用户位置或 IP 地址等上下文决定是否对具体文件启用 Information Rights Management。启用后可限制下载、复制和打印；该能力把原本针对整个应用的上下文访问限制进一步细化到文档层面。

### 用途

企业和学校可以按设备或网络环境对敏感 Drive 文件实施更细的外泄防护，例如只允许符合访问条件的上下文执行文件操作。

### 证据与限制

功能默认关闭，需要管理员为文件创建附带 CAA access level 的 DLP 规则；用户可用操作取决于管理员配置。博客只说明控制机制，不提供实际阻止外泄的测量结果，且适用版本限于列出的 Enterprise、Education、Frontline 和 Essentials 版本。

[原文](https://workspaceupdates.googleblog.com/2024/07/combine-data-loss-prevention-rules-with-context-aware-access-conditions-for-more-file-protections.html)
