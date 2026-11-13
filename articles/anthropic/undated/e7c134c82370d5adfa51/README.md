# Claude 在 Lean 中形式化费马大定理：Anthropic 技术报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/0e469ae87a0318cef9aa9fc653aabaeead0d5ebd3e31f3f1fa9b077be746a118.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 Anthropic 团队于2026年8月7日至17日（东部时间）用 Claude 在 Prove2Me 平台上自动形式化费马大定理的过程。多个 Claude 智能体并行工作，自行撰写、互查并证明约30,300张卡片中的陈述，人类只写了目标定理的一行陈述，未写任何数学或 Lean 代码。证明沿用 Wiles 与 Taylor–Wiles 的经典路线：反例给出 Frey 曲线，经 Mazur 定理、Langlands–Tunnell 定理、3–5 切换、模性提升（R=T）和 Ribet 降水平，最终归约到水平2无尖形式。最终版本含 29,511 个定理、约53.3万个局部辅助引理、约1,300万行 Lean 代码（不含 Mathlib）。检查方式：平台外的独立重编译、Lean 内核重放，以及两个第三方工具（comparator 与 Rust 实现的 nanoda）确认仅使用 Lean 三个标准公理、无 sorry，并从该陈述推导出 Mathlib 的 FLT 表述。报告还收录 Claude 推理过程的逐字摘录及其对证明的自评：证明不可读、不通用、文件间大量重复，无法直接进入 Mathlib。

### 用途

了解大规模智能体自动形式化数学证明的运行流程（依赖图拆卡、互查陈述、独立复核）、其验证标准与现有局限，可作为评估 AI 形式化数学工作质量与复用价值的参考。

### 证据与限制

平台上的 Proved 标记与端到端检查是两回事，最终结论依赖离线重编译、内核重放与第三方工具核验；报告未独立核实摘录中 Claude 的数学论断；证明的深结果均为论证所需的受限版本，官方文档明确指出不应引用为一般经典定理的形式化；代码大部分为机器生成，未达 Mathlib 入库标准。

[原文](https://www-cdn.anthropic.com/9e431dff043da6538d99d6c2d231b670aa3da263.pdf)
