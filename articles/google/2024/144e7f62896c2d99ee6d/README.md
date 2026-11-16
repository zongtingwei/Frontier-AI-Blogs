# 加密 Excel 文件可导入并转换为客户端加密 Sheets

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-02-26

博客宣布该功能正式可用：启用客户端加密后，用户可以把敏感 Excel 文件导入并转换为 Google Sheets，同时保留客户端加密带来的密钥控制。仅支持 .xlsx 文件；导入时不支持的 Excel 功能会被忽略，文件上限为 100MB，最多导入 1000 万个单元格。管理员可在域、组织单位或群组级别启用客户端加密。

### 用途

适合需要在 Google Sheets 中协作处理敏感 Excel 数据、又要求组织控制加密密钥和身份认证服务的团队。

### 证据与限制

仅面向 Enterprise Plus、Education Plus 和 Education Standard；不支持其他 Excel 或表格文件类型，且导入存在 100MB 和 1000 万单元格限制。不支持的 Excel 特性会被忽略，实际可用性取决于管理员是否启用客户端加密。

[原文](https://workspaceupdates.googleblog.com/2024/02/import-convert-excel-files-into-client-side-encrypted-google-sheets-now-generally-available.html)
