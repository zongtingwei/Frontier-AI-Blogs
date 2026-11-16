# Protected Computing 如何结合端侧与云端技术保护隐私

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-02-01

博客介绍 Protected Computing 的三项原则：减少数据存储、去标识化和限制访问，并将联邦学习、差分隐私、全同态加密列为技术基础。文章以 Android Private Compute Core 的隔离式端侧处理、VPN 流量加密与 IP 隐藏、Android Backup 端到端加密为例，说明当时的隐私保护设计，并讨论其在 Privacy Sandbox 和 passkeys 中的应用方向。

### 用途

可用于按数据最小化、身份关联和访问权限三个维度梳理隐私设计，并比较端侧处理与设备外数据保护的不同机制。

### 证据与限制

文章是官方架构与产品介绍，没有提供独立安全审计或量化隐私评估；各技术对应不同场景，不能据此认定所有功能同时采用全部保护措施，历史功能也不代表当前可用性。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/how-we-achieve-privacy-through-innovation)
