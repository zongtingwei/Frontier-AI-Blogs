# Google与WHO合作开发支持离线工作的Android FHIR SDK

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-08

博客介绍Google与WHO合作建设开源Android SDK，以FHIR标准缓解医疗应用数据格式分散和交换困难。SDK支持本地存储与处理、离线工作及联网后同步，并提供数据访问和搜索组件；官方称应用存储数据经过强加密，SDK不向Google发送或共享数据。WHO当时正用它开发基于SMART Guidelines的急救场景决策支持应用EmCare，SDK更广泛发布仍在计划中。

### 用途

为低连接环境中的医疗应用开发提供架构参考，包括离线优先、标准化数据交换及基于指南的决策支持组件。

### 证据与限制

文章介绍的是开发中的SDK及应用方向，未给出部署规模、开发时间节省或临床效果的实测结果。加密和不向Google共享数据是文中的设计与功能陈述，不是独立安全审计结果。

[原文](https://blog.google/innovation-and-ai/technology/health/working-who-power-digital-health-apps)
