# Claude Tag 在 Anthropic 充当 CI/CD 故障值班响应代理

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-08-18

博客介绍 Anthropic CI 团队工程师用 Claude Tag 搭建的值班代理：通过 Slack 频道、MCP 连接器（Grafana、PagerDuty、GitHub、Kubernetes 等）和 markdown 技能文件实现故障检测、分诊、修复与交接。官方报告称 Claude 通常在 15 分钟内发布首份情况报告，事故开后中位 14 分钟给出首个基于证据的分析，最快 4 分钟指出根因。系统通过 lessons.md 记录经验形成自我改进循环，并提供 oncall-kit 供团队复用。

### 用途

了解如何用 Claude Tag、MCP 连接器和技能文件搭建 CI/CD 值班代理，覆盖检测、分诊、修复、验证与交接各环节；GitHub 上的 oncall-kit 可将团队事故历史转为分诊 playbook，适合工程团队参考落地自己的 AI 值班流程。

### 证据与限制

数据（如 15 分钟内首发分析、8 倍代码量）为 Anthropic 内部自报，未经独立验证；效果依赖其内部工具链与权限设置，其他团队需自行调整；博客自述报告格式需多次迭代才达到可读标准。

[原文](https://claude.com/resources/articles/ai-ci-cd-on-call)
