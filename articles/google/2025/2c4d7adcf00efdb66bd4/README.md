# Google Meet 日志新增通话端点加密类型字段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-07

博客介绍，Google Meet 日志事件新增 encryption_type 字段，用于区分通话端点采用标准云端加密还是客户端加密；管理员也可通过 Admin Reports SDK API 获取 cloud_encryption 或 cse_encryption 值。该更新当时正向快速发布和定期发布域推出，所有 Workspace 客户可在审计与调查工具中查看，部分客户还可使用安全调查工具。

### 用途

可按通话端点检查实际记录的加密类型，并通过 API 将该字段纳入审计查询或报告。

### 证据与限制

该更新增加的是日志可见性，原文未说明会改变加密配置或强制启用客户端加密，也未提供历史日志回填范围或具体完成日期。安全调查工具仅面向部分 Workspace 客户。

[原文](https://workspaceupdates.googleblog.com/2025/08/meet-cse-audit-log-encryption-type.html)
