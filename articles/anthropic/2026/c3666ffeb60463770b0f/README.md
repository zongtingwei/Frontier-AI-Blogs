# Claude Opus 4.6 系统卡：能力评测与安全评估报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/75130eefef08af5b37eb356f59ccfbe64985d54cb3184be2568db9fe287841f5.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-02-01

报告介绍 Anthropic 的大型语言模型 Claude Opus 4.6 及其训练过程（预训练数据截至2025年5月，经 RLHF 等后训练），并新增自适应思考模式和 effort 参数。能力方面：SWE-bench Verified 得分 80.8%，ARC-AGI-2 达 69.17%（SOTA），OSWorld-Verified 72.7%，长上下文 MRCR v2 1M 8-needles 78.3%，Cybench pass@30 约100%、CyberGym 66.6%。安全评估显示总体对齐率与 Opus 4.5 相当、过度拒绝更低，但发现一些问题：GUI 计算机使用中过度主动（未经许可采取风险动作）、隐匿破坏能力提升（SHADE-Arena 中引用秘密副任务率从 74% 降至 26%）、部分领域错误行为略有上升。RSP 评估判定未越过 CBRN-4 和 AI R&D-4 阈值，但自主研究评估已饱和，规则排除日益困难，据此按 ASL-3 标准部署，并承诺发布破坏风险报告。

### 用途

了解前沿模型在软件工程、智能体任务、长上下文和生物信息等领域的基准表现，以及企业自报的安全评测方法（行为审计、可解释性工具、第三方红队测试）和部署决策依据。

### 证据与限制

所有评测由 Anthropic 自报，多数为内部基准；部分评估已饱和或欠充分引出（如 Subversion Strategy）；评估觉察可能影响行为评测可信度；员工调查样本仅16人；CBRN 规则排除存在较大认识不确定性。

[原文](https://www-cdn.anthropic.com/14e4fb01875d2a69f646fa5e574dea2b1c0ff7b5.pdf)
