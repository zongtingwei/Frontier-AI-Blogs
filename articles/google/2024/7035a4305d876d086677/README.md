# Google Cloud Directory Sync遵循冲突账号管理设置

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-09-10

Google Cloud Directory Sync（GCDS）在创建新用户时遇到冲突的非托管账号，将遵循Admin console中配置的冲突账号管理设置。根据管理员配置，用户可能收到转移账号邀请；若不接受，管理员可能用托管账号替换该账号，用户会获得新的@ gmail.com地址，而原内容保留在非托管个人账号中。

### 用途

可减少把用户账号迁移到企业账号时的手动处理，并让目录同步行为与组织既有管理策略一致。

### 证据与限制

实际处理结果取决于管理员在Admin console中的设置；博客未说明迁移成功率、耗时或对所有账号类型的兼容性。该功能面向所有Google Workspace客户。

[原文](https://workspaceupdates.googleblog.com/2024/09/google-cloud-directory-sync-complies-with-conflicting-account-mgmt-settings.html)
