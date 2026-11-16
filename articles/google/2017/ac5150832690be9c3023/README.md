# Rocro 基于 GCP 构建开发者效率工具

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-12-08

博客介绍 Sony Network Communications 子公司 Rocro 基于 Google Cloud Platform 开发三款 CI SaaS 产品：Inspecode（源码审查）、Docstand（API 文档生成）和 Loadroid（负载测试），2015 年春启动并于内部验证后对外发布。团队选择 GCP 主因是 App Engine 全托管平台免设专职基础设施工程师，开发者可随时自行部署；同时用 Kubernetes Engine 的 Job 功能为每次 git push 运行隔离容器任务，可按 Job 限制 CPU 并轻松清理，并使用 Cloud Storage 和 Cloud Datastore。

### 用途

展示小团队如何用全托管与多租户隔离技术低成本运营 SaaS，可供规划 CI 类服务架构时参考。

### 证据与限制

为厂商自述案例，未提供量化性能或成本数据；产品可用性与技术栈均为当时情况。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/building-tools-gcp-help-developers-be-more-efficient)
