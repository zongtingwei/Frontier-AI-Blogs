# Google Groups 统一审计日志登陆 G Suite 与 GCP

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-05-23

博客介绍两项变化：一是 G Suite Admin SDK Reports API 新增名为 groups_enterprise 的统一日志，覆盖此前分散在 groups 和 admin 日志中的所有产品和 API 的群组及成员变更；二是将 Google Groups 信息加入 Stackdriver 的 Cloud Audit Logs，属于可选启用功能，且不改变 G Suite 管理控制台中日志的可见性。

### 用途

管理员可用统一的 groups_enterprise 日志简化群组管理与访问监控；GCP 用户可在 Cloud Audit Logs 中查看群组信息，以加强使用 IAM 政策授权 GCP 资源时的安全与审计透明度。

### 证据与限制

GCP Cloud Audit Logging 默认关闭，需在管理控制台的法律与合规共享选项中启用；groups_enterprise 日志当时仅在 API 中可用，管理控制台支持为“将来”计划。

[原文](https://workspaceupdates.googleblog.com/2019/05/google-groups-audit-logs-adminsdk-gcp-api.html)
