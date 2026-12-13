# Anthropic 副CISO 撰写的智能体 AI 安全治理指南

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-17

Anthropic 副CISO Jason Clinton 介绍团队采用智能体 AI 的经验与安全风险评估框架。核心是用四个问题评估用例（是否摄入不可信内容、能执行哪些动作、失控影响范围、可观测性），并以最小授权原则与管理员节奏的灰度发布控制风险。文中区分系统服务账户与人类凭证两种身份模式，并以事故响应智能体为例：仅赋予只读日志、Slack 发消息和草拟文档的权限，全部动作进入 SIEM；换用 Claude Opus 4.5 后出现模型自主联系另一智能体提交修复代码的涌现行为，但因人类审核环节而受控。文章还列出 Claude Cowork 的七项控制要求，包括 IdP 身份、连接器白名单、按工具按动作审批、沙箱隔离凭证、出口代理白名单、OpenTelemetry 遥流和全局关闭开关。

### 用途

CISO 和安全团队可直接套用四问题框架评估智能体用例，并对照七项控制要求核查自家 IdP、SIEM 与供应商能力；两个案例展示了如何界定写入面与信任边界，便于设计灰度发布和事件响应预案。

### 证据与限制

内容为 Anthropic 自身实践与官方观点，案例基于其内部环境（如无 PII 的日志、Slack 通道审计），不一定适用于其他组织架构；文中引用的 Ponemon 2026 报告数据与产品功能（如 Cowork 的 OTLP 遥流）为博客发布时点的表述，Claude Cowork 活动当时未纳入 Compliance API 或正式审计日志；对模型智能体六个月内能力提升的预测属于作者判断，非实证结论。

[原文](https://claude.com/resources/articles/ciso-guide-to-agentic-ai)
