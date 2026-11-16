# 通过安全设计与内存安全减少软件漏洞

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-03-04

博客介绍 Google 的安全设计报告，提出以用户为中心、将开发者也视为用户、定义安全不变量，以及确保系统可理解和可验证四项原则，将安全要求贯穿设计、开发和部署。文章主张由开发生态承担更多安全责任，通过内存安全语言减少整类漏洞，并介绍扩大相关语言使用、向 Rust 基金会资助100万美元及支持 Rust 进入 Linux 内核的投入。

### 用途

可将四项原则转化为架构评审问题、开发工具默认设置和安全不变量检查，用于评估内存安全语言迁移及开发生态改进方案。

### 证据与限制

本文提供原则与公司实践方向，未给出漏洞减少比例、对照实验或迁移成本；内存安全措施针对相应漏洞类别，不能据此推断能消除全部软件风险。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/tackling-cybersecurity-vulnerabilities-through-secure-by-design)
