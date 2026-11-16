# Google Keep 增加审计日志与管理 API

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-05-27

博客介绍 Google Keep 用户活动审计日志和新 API。审计日志可记录用户对笔记的操作、协作者增删及附件上传或删除，并可通过 Reports API 纳入自动化报告；日志不包含笔记或附件内容。随后推出的 Keep API 可供管理员和获授权应用管理组织级访问控制。

### 用途

管理员可监控 Keep 活动、开展合规审计并自动化报告；开发者可用 API 管理访问控制，支持企业数据保护场景。

### 证据与限制

审计日志只记录发生了何种操作，不记录笔记或附件内容；新 API 当时仍将在随后几天开始推出。功能仅适用于 Google Workspace，不适用于个人 Google 账号。

[原文](https://workspaceupdates.googleblog.com/2021/05/keep-audit-logs-and-api.html)
