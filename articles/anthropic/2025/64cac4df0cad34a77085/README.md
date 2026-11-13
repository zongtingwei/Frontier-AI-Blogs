# 开发安全可信智能体的框架

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-04

文章提出负责任智能体开发的早期框架，围绕人类控制、行为透明、价值对齐、跨任务隐私和交互安全五项原则展开。文中以当时 Claude Code 的只读默认权限、可中断操作和实时任务清单，以及 MCP 的访问控制为例，说明如何兼顾自主执行与监督。文章也指出，智能体可能误解目标、泄露跨场景信息或遭受提示注入，相关控制需要随应用情境持续改进。

### 用途

可作为智能体设计评审的参考，重点检查高风险动作授权、进度可见性、数据隔离、连接器权限及外部输入防护。

### 证据与限制

框架仍属早期原则性指导，未证明这些机制足以解决价值对齐或提示注入；示例和历史产品行为也不能直接当作当前功能保证。

[原文](https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents)
