# BeyondCorp第四篇研究论文：迁移过程中兼顾生产力与安全

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-20

博客介绍Google BeyondCorp安全团队发布第四篇研究论文《Migrating to BeyondCorp: Maintaining Productivity While Improving Security》。BeyondCorp是Google自2010年起采用的零信任网络安全模型，取代公司VPN，按用户身份和所用设备对单个服务授权访问，而非内网/外网的二元模式。迁移过程让Google发现了被认为早已下线的服务、缩小攻击面并支持全球扩展。同年3月Google以Cloud Identity-Aware Proxy（IAP）形式对外提供BeyondCorp的部分能力。论文覆盖员工迁移流程、TechStop服务台支持、边界情况处理、访问拒绝诊断工具、自助文档和宣传推广。

### 用途

可按图索骥获取BeyondCorp四篇公开研究论文，理解零信任迁移的具体步骤与运维要点（服务台、诊断工具、自助文档），以及评估Cloud IAP这类按区域、时间、角色和组做细粒度访问控制的方案。

### 证据与限制

内容基于Google自身迁移经验，属厂商实践总结；其效果描述为Google内部自述，其他组织适用性需结合自身环境评估。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-use-beyondcorp-ditch-your-vpn-improve-security-and-go-cloud)
