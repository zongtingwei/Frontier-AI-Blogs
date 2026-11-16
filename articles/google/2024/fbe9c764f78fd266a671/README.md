# 用多方审批保护敏感管理员操作

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-04-09

Google 推出 multi-party approvals，要求一名管理员发起敏感设置变更后，由另一名超级管理员审批。受保护设置包括两步验证、账户恢复、Advanced Protection、Google session control、Login Challenges 和 Passwordless（测试版）；审批人可查看影响范围及变更前后配置，批准后操作会自动执行。

### 用途

拥有多个超级管理员的组织可为高风险身份和登录设置增加复核环节，降低未经授权或误操作变更的可能性。

### 证据与限制

该功能默认关闭，仅适用于符合条件且拥有至少两个超级管理员的 Workspace 版本；公告称2024年4月9日开始扩展推出，可能超过15天。

[原文](https://workspaceupdates.googleblog.com/2024/04/multi-party-approvals-for-sensitive-admin-actions.html)
