# Google Private AI Compute 新增服务器端持久私有记忆架构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-09-23

博客介绍 Google 将为 Private AI Compute 平台增加私有、持久的服务器端记忆层。用户数据密封在云端加密存储中，解密密钥仅保存在用户个人设备上，通过硬件强制安全飞地（secure enclave）与端到端加密通道临时解密处理请求，随后立即重新加密。此前该平台及类似方案均为无状态设计，任务结束即清除上下文。

### 用途

了解 Private AI Compute 从无状态架构转向跨设备持久记忆的技术方案，包括设备持有密钥、隔离内存处理及配套的防篡改软件公开记录与独立安全审计结果，可用于评估云端 AI 隐私架构设计。

### 证据与限制

为官方技术更新与架构描述，宣称的未来能力尚未展示实际产品落地结果；独立审计结果仅提供概述，具体安全证明需查阅技术简报原文。

[原文](https://deepmind.google/blog/advancing-private-ai-compute-with-secure-server-side-memory)
