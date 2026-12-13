---
article_id: f1c8a24bf896d288a180
source_content_hash: c539205bde9ccc7885bc887211529689e7b2d6a60453e6bd0e35c56bc43b7fac
generated_at: '2026-12-13T12:34:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c539205bde9ccc7885bc
source_anchor: a compromised or prompt-injected agent introducing a malicious change;
  supply-chain and dependency poisoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:50+00:00'
  source_content_hash: c539205bde9ccc7885bc887211529689e7b2d6a60453e6bd0e35c56bc43b7fac
  reading_scope: full_text
---

# Anthropic 如何保护 AI 原生软件开发生命周期的安全

Anthropic 副 CISO Jason Clinton 介绍其安全工程团队如何在 AI 编写约 80% 合并代码、工程师每季度产出较 2021-2025 年均值提升 8 倍的背景下重构安全流程。文章按规划、编码、测试（CI）、部署（CD）、监控与治理六个阶段展开：规划阶段用接入内部知识索引的 Claude PSR 应用做安全评审；编码阶段通过 CLAUDE.md、/security-review 与虚拟机加出口白名单缩小影响范围；CI 阶段用多个窄范围评审 agent 结合 SAST 工具，PR 实质性评审意见占比从 16% 升至 54%，估算约三分之一 claude.ai 历史事故 bug 可被现有自动化流程发现；监控阶段让单用途权限的告警 agent 写事后报告但不能自动部署修复；治理上按风险分层、shadow mode、抽样审计并将所有 agent 行为路由至 SIEM。

**阅读价值：**为安全团队和 CISO 提供一套可参照的 AI 原生 SDLC 安全控制清单与四条可迁移原则（把 agent 接入组织上下文、最小代理与硬边界、多 agent 门控评审、单用途 agent 身份），可用于设计自己组织的 agentic 代码评审、agent 权限隔离与治理审计机制。

**证据与限制：**内容为 Anthropic 自报的内部实践与效率数据（如评审占比提升、1/3 bug 捕获估算均为公司估计），非独立审计结果；引用的 OSS 漏洞发现、客户案例（Intercom、CircleCI）为各自自报；部分流程依赖 Claude Code、Claude Tag 等特定产品，且文中强调随模型能力演进需不断重审流程。

[原文](https://claude.com/resources/articles/how-anthropic-secures-its-ai-native-software-development-lifecycle)
