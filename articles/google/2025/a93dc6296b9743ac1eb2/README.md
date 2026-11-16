# Workspace 多方审批新增逐项配置、渠道区分和审批角色委派

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-06-27

博客介绍敏感管理员操作的多方审批细化控制：管理员可逐项选择需要审批的设置，并为 API 与管理控制台支持的操作分别配置审批规则。超级管理员可通过新角色委派审批人员；审批者必须同时具有对应操作的 reviewer 和 requester 权限，确保其本身有权执行该操作，从权限设计上减少越权或误操作风险。

### 用途

可用于设计按操作风险分级的双人审批流程，并核对审批人员的实际执行权限，避免仅拥有审批角色却缺乏底层操作权限。

### 证据与限制

功能当时默认关闭，符合资格的客户须有至少两个超级管理员账户；适用于 Enterprise Standard、Plus、Education Standard、Plus 及 Cloud Identity Premium。2025年6月27日起延长推出，预计7月底完成，原文未提供实际完成验证或安全效果量化数据。

[原文](https://workspaceupdates.googleblog.com/2025/06/more-granular-controls-for-multi-party-approvals-for-sensitive-admin-actions.html)
