# Google Vault 导出操作新增多方审批

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-10

博客介绍将多方审批扩展至 Google Vault 的创建导出操作：启用后，管理员在 Vault 界面发起导出，须由另一名获授权管理员在管理控制台审批后才能执行。审批人可为超级管理员或获委派角色的管理员，会收到邮件通知；请求三天未获批准即过期，Vault 审批可与其他设置分开启用。

### 用途

可为敏感数据导出建立双人审核流程，并通过角色委派分配审批职责。

### 证据与限制

默认关闭，要求符合许可条件且至少有两个超级管理员账号。适用 Enterprise Standard/Plus、Enterprise Essentials Plus、Education Standard/Plus；API 发起的导出不要求多方审批。本文明确新增的是创建导出审批，不能据安全描述推断所有搜索或删除操作均受保护。

[原文](https://workspaceupdates.googleblog.com/2025/12/protect-vault-actions-multi-party-approvals.html)
