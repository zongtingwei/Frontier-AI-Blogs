# Google 的分级访问安全模型介绍

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-04-20

博客介绍 Google 内部如何用分级访问模型管理超过 61,000 名员工的设备：按数据敏感度将内部服务划分信任层级，访问时验证用户凭据并查询设备状态评估风险，只有设备风险与所需信任层级匹配才授予访问。文中还列出实施的三个要点：设备清单与数据、访问决策网关、服务敏感度分类，并将该模型与 BeyondCorp 及 Identity-Aware Proxy 关联。

### 用途

IT 管理员可据此参考在企业内部署基于设备状态与角色信任层级的动态访问控制，并使用配套的实践电子书。

### 证据与限制

内容基于 Google 自身实践描述，非通用产品评测；具体实现细节需参考文中链接的电子书。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/mobility-best-practice-connected-workspaces-tiered-access-google)
