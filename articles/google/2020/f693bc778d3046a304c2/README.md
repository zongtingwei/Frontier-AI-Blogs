# 允许特定应用豁免会话时长策略

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-11-23

Google Cloud 会话控制新增可信应用豁免机制。Cloud Identity 管理员可将无法妥善处理重新认证、或使用用户凭据执行服务器到服务器任务的特定应用加入可信列表，使其他 GCP 管理界面继续执行会话时长限制。该功能默认关闭，需要管理员手动启用。

### 用途

适合逐步部署重新认证策略，在降低敏感数据未授权访问风险的同时，避免少数不兼容应用因会话到期而崩溃或无法运行。

### 证据与限制

豁免应用不会受到会话时长约束，可能降低统一重新认证策略的覆盖范围；功能仅面向管理员，原文未说明具体会话时长或应用兼容性测试结果。

[原文](https://workspaceupdates.googleblog.com/2020/11/session-length-cloud-console-update-exempt-apps.html)
