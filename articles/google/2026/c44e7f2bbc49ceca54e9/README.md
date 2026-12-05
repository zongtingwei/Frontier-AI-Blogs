# Google 宣布 2029 年后量子密码学迁移时间线

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-03-25

Google 官方博客宣布 2029 年完成向后量子密码学（PQC）迁移的时间线，依据量子计算硬件、纠错和量子分解资源估算的进展调整。博客指出加密面临“先存储后解密”的现实威胁，数字签名则需在密码学相关量子计算机（CRQC）出现前完成迁移，因此威胁模型优先保护认证服务。博客介绍 Android 17 将按 NIST 标准集成基于 ML-DSA 的 PQC 数字签名保护，并提及 Chrome 与 Cloud 的既有 PQC 支持及 Cloud 博客的企业准备指南。

### 用途

帮助工程团队了解 Google 制定的 PQC 迁移时间线和威胁模型排序思路，作为规划自身认证服务与数字签名迁移、参考企业准备指南的依据。

### 证据与限制

内容为 Google 官方立场与时间表，依赖其对量子计算进展的判断；具体技术细节（如 ML-DSA 集成）指向其他博客，本文未展开。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/cryptography-migration-timeline)
