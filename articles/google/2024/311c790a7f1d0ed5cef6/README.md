# Google Apps Script 和 Sheets 的 URL 允许列表与审计日志

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-07-31

Google Workspace 为 Apps Script 和 Sheets 访问外部内容增加 URL 访问日志及允许列表。管理员可在审计与调查页面查看被访问的 URL，并限制组织用户在 Apps Script 和 Sheets IMPORT 函数中只能使用获准地址，以加强数据外泄控制。

### 用途

管理员可据访问日志识别外部数据来源，再建立组织级 URL 允许列表，细化 Apps Script 与 Sheets 的外部访问治理。

### 证据与限制

只有设置允许列表后才会限制 URL；未设置时不会限制。功能适用于指定 Google Workspace 版本，终端用户没有单独设置。

[原文](https://workspaceupdates.googleblog.com/2024/07/allowlist-and-audit-logs-for-urls-from-google-sheets-google-apps-script.html)
