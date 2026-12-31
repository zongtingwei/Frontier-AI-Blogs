# Qodo 基于 Codex 插件为 AI 代码审查注入组织上下文

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-11-02

博客介绍 Qodo 通过 Codex 市场插件，将代码库规则、组织知识与 pull request 历史提供给 Codex，使编码代理在写代码前检索规则、写完后由 Qodo 独立审查并在同一会话中返回结果。其目标是在客户环境可跨 10000 以上仓库（含不同 Git 提供商和 Kafka 连接的服务）的场景下发现跨仓库的 P0 问题。文中还提到 Qodo 团队用 GPT-6 Astra 的高 effort 设置做开发与知识工作，并考虑用 OpenAI 的 Decisions API 从约 200 条规则中先筛选适用项再交给语言模型推理。

### 用途

了解如何在编码代理工作流中引入组织级代码规则与独立审查环节，以及用 Decisions API 预筛规则以降低推理成本的做法，可为搭建自动化代码审查流程提供参考。

### 证据与限制

内容以 Qodo 高管和员工的自述与愿景为主，跨仓库 P0 检出能力、效率提升等均属公司自报，博客未提供独立评测数据；'软件工厂'等设想为规划描述，不代表已交付功能。

[原文](https://openai.com/index/qodo-codex-plugin)
