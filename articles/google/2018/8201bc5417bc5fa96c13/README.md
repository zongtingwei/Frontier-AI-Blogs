# Google 说明 CPU 漏洞对 Cloud、G Suite 与 Chrome 客户的影响

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-01-03

博客介绍 Google Project Zero 发现的影响现代微处理器的行业性 CPU 漏洞后各产品的应对：G Suite 应用已全部更新以阻断已知攻击向量，用户无需操作；GCP 已借助 VM Live Migration 在无停机、无强制维护窗口、无需重启的情况下完成更新。自建操作系统镜像的客户可能需自行打补丁，Chrome 用户可启用 Site Isolation 作为额外加固。

### 用途

帮助 GCP、G Suite 与 Chrome 客户判断自身是否需要采取行动，并指引自建系统镜像客户查阅安全公告、指导 Chrome 用户开启 Site Isolation。

### 证据与限制

为当时（2018 年初）的产品防护状态说明；自建操作系统客户仍需自行更新，后续更新需查看 Compute Engine 安全公告页面。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/what-google-cloud-g-suite-and-chrome-customers-need-know-about-industry-wide-cpu-vulnerability)
