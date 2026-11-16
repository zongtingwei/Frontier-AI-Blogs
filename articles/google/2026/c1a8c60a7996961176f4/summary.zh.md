---
article_id: c1a8c60a7996961176f4
source_content_hash: bf2cc6763d08591e496a7d96baa2d82a78f788b27c05c279d3a594a997ee351c
generated_at: '2026-11-16T15:42:18+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bf2cc6763d08591e496a
source_anchor: general capability levels are first manifested through coordination
  in groups of sub-AGI individual agents with complementary skills and affordances
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:18+00:00'
  source_content_hash: bf2cc6763d08591e496a7d96baa2d82a78f788b27c05c279d3a594a997ee351c
  reading_scope: full_text
---

# Google DeepMind 报告：分布式 AGI 安全与虚拟智能体沙盒经济框架

该技术报告由 Google DeepMind 研究者撰写，提出“拼缀 AGI”假设：通用智能可能不是先以单一单体系统出现，而是由多个各具互补技能和工具的 sub-AGI 智能体通过网络协调而涌现。报告认为智能体间通信协议（如 MCP、A2A）的普及与经济激励驱动的高度专业化智能体生态可能加速这一进程，使 AGI 涌现缺乏清晰的到达时刻。报告据此提出分布式 AGI 安全的纵深防御框架，包含四层：一是市场设计，即在不可渗透或半渗透的虚拟智能体沙盒经济中，通过绝缘隔离、激励对齐（如对信息污染征收类庇古税的动态数据写入费）、不可篡改账本、熔断机制、加密身份绑定法律所有者、声誉与质押信任、智能合约、最小权限角色控制以及静态/动态/紧急三级能力上限来防范失控智能；二是个体基线安全，包括对抗鲁棒性、可中断性、本地沙盒、对齐、可解释性与恶意提示防御；三是监测与监督，覆盖实时系统性风险指标、独立人类监督、基于交互图分析的 proto-AGI 涌现检测、红队测试与取证工具，并指出静态阈值易受 Goodhart 定律规避；四是监管机制，涵盖集体责任的法律框架、标准合规、保险、反垄断税、国际协调与防止基础设施被俘获。报告明确承认其针对的是未来大规模集成智能体网络而非当前生态，多数机制尚待实际开发。

**阅读价值：**为 AI 安全研究者、治理与政策制定者提供一份系统性参考框架：将多智能体安全从单智能体对齐扩展到系统治理层面，可据此设计智能体沙盒实验、市场机制原型（如熔断器、声誉系统、外部性税收）以及 proto-AGI 涌现的监测指标，为前瞻性风险评估和政策讨论提供结构化清单。

**证据与限制：**这是立场性框架论文，属前瞻性概念设计而非实证研究；报告自述多数提议机制“尚未在实践中充分发展”，是开放研究挑战。拼缀 AGI 假设本身是推测性的，当前无单体模型满足报告列出的通用智能全部能力要求，多数模型长时程软件工程任务表现低于3小时（引用 Kwa et al., 2025）。框架针对未来大规模智能体网络，对当下生态的适用性有限。

[原文](https://arxiv.org/pdf/2512.16856)
