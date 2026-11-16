# Cloud Identity Groups API：审计嵌套群组成员关系

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-10-09

Google 推出 Cloud Identity Groups API 的开放测试版，提供间接成员可见性、成员层级和成员检查接口，用于识别直接与间接群组成员。管理员和开发者可据此审计复杂群组结构、核查资源访问范围，并将群组信息导出到支持 DOT 格式的可视化工具。

### 用途

适合安全团队调查可疑账号的全部群组关系，管理员开展审计与合规核查，以及开发者生成嵌套群组层级图。

### 证据与限制

博客称该功能当时处于开放测试版，仅适用于 Enterprise Standard、Enterprise Plus、Enterprise for Education 和 Cloud Identity Premium；不适用于列出的 Essentials、Business、旧版 G Suite 及 Nonprofits 方案。

[原文](https://workspaceupdates.googleblog.com/2020/10/new-apis-view-visualize-google-group-membership.html)
