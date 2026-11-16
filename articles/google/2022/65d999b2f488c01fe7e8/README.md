# Alert Center 新增 VirusTotal 委派权限

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-11

博客介绍 Alert Center 的 VirusTotal 报告查看权限控制。此前拥有 Alert Center 权限的管理员可访问全部 VirusTotal 报告；更新后，管理员可以决定哪些管理员拥有查看权限。功能启用后，部分管理员可能失去访问权，超级管理员需在 Admin Privileges > View VirusTotal Reports 中重新授予。

### 用途

适合将敏感威胁调查报告的访问范围限制在有适当职责的管理员内，并通过权限分工管理 VirusTotal 调查层。

### 证据与限制

博客明确说明 VirusTotal 仅作为告警之上的调查层，不直接用于检测或告警，且 Google 不向 VirusTotal 共享客户信息。功能只面向列出的 Workspace 版本，其他版本不可用。

[原文](https://workspaceupdates.googleblog.com/2022/05/delegated-admin-virustotal-privilege.html)
