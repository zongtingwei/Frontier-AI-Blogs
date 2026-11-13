---
article_id: 64cac4df0cad34a77085
source_content_hash: 8dc57837b70112935824e009b38c3f690decf2f16e99d1d185a2939b0c631514
generated_at: '2026-11-13T06:33:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fafc6f2b09b62a
source_anchor: A central tension in agent design is balancing agent autonomy with
  human oversight.
validation: schema, Chinese text, exact source anchor, source version
---

# 开发安全可信智能体的框架

文章提出负责任智能体开发的早期框架，围绕人类控制、行为透明、价值对齐、跨任务隐私和交互安全五项原则展开。文中以当时 Claude Code 的只读默认权限、可中断操作和实时任务清单，以及 MCP 的访问控制为例，说明如何兼顾自主执行与监督。文章也指出，智能体可能误解目标、泄露跨场景信息或遭受提示注入，相关控制需要随应用情境持续改进。

**阅读价值：**可作为智能体设计评审的参考，重点检查高风险动作授权、进度可见性、数据隔离、连接器权限及外部输入防护。

**证据与限制：**框架仍属早期原则性指导，未证明这些机制足以解决价值对齐或提示注入；示例和历史产品行为也不能直接当作当前功能保证。

[原文](https://www.anthropic.com/news/our-framework-for-developing-safe-and-trustworthy-agents)
