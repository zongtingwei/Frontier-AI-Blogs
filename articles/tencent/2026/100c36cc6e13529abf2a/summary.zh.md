---
article_id: 100c36cc6e13529abf2a
source_content_hash: 7cfae0d010cf0b9e398638e20b443631a4de4c7670cd8965f6b915c6307ac0c7
generated_at: '2026-12-04T02:20:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7cfae0d010cf0b9e3986
source_anchor: These problems range from specialized open questions to well-known
  conjectures in their respective fields
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-04T02:20:45+00:00'
  source_content_hash: 7cfae0d010cf0b9e398638e20b443631a4de4c7670cd8965f6b915c6307ac0c7
  reading_scope: full_text
---

# 腾讯混元 Hy4：用140个未解数学问题评测开源模型并给出证明结果

博客介绍腾讯混元团队构建 HYM140 基准：140 个明确陈述的未解数学问题，覆盖几何、分析、代数、数论、组合、图论与理论计算机科学，用于评测 GPT-6.1 Sol、GPT-5.6 Sol、Hy4、Kimi K3.1 Pro、DeepSeek V4.1 Flash、Qwen4-Max 和 GLM-5.4 等 7 个模型。官方报告 GPT-6.1 Sol pass@1 达 59.3%（每次约 $1.55）；Hy4 报告 26.4%，声称解决 52 道题，含 1961 年 Hammer 提出的定向点 X 射线唯一确定凸体问题的平面反例，并配合多智能体系统 HyProver 将结果推广到任意维 α-chord 函数，另在平流扩散方程正则性、反应扩散水平集展平猜想和两比特 stoquastic 图哈密顿量 StoqMA 完备性上报告进展。博客还报告各模型幻觉率，并宣布开放 Hy4 权重、52 道题的完整思维链轨迹及 HyProver 源码。

**阅读价值：**可用于了解用未解开放问题评测模型数学研究能力的基准设计思路（避免基准污染）、各模型的准确率—成本—幻觉率对比数据，以及几何断层摄影、偏微分方程正则性和哈密顿复杂度等方向上模型给出的证明构造思路；已开放的思维链轨迹和 HyProver 代码可供复现与审查。

**证据与限制：**结果为官方自报：证明由 GPT-6 Astra (max) 评分并结合人工专家核验，评测在 Claude Code 或 Codex harness 下运行，各模型推理强度与成本口径不同；文中所称"解决"的开放问题及其反例与证明未经独立同行评审，论文引用与模型版本表述均为博客当时的报告，实际正确性需以后续学术审查为准。

[原文](https://hunyuan.tencent.com/hymath)
