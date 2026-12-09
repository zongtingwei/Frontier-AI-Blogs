---
article_id: 91be6911db9bb49b862a
source_content_hash: 31505c6d456e9cd7496bdd92f788a896bbd3e77516ea76c78726ee194d5a80c2
generated_at: '2026-12-09T01:18:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 31505c6d456e9cd7496b
source_anchor: Stanislas Polu 1 Jesse Michael Han 1 Kunhao Zheng 2 Mantas Baksys 3
  Igor Babuschkin 1 Ilya Sutskever 1
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:18:38+00:00'
  source_content_hash: 31505c6d456e9cd7496bdd92f788a896bbd3e77516ea76c78726ee194d5a80c2
  reading_scope: full_text
---

# 形式化数学命题课程学习：GPT-f 专家迭代在 Lean 上的技术报告

报告（arXiv:2202.01344）将专家迭代（证明搜索与训练交替进行）应用于 GPT-f 语言模型在 Lean 定理证明环境中，并提出 lean-gym REPL 接口以并行化证明搜索。模型为 774M 参数 decoder-only Transformer，先用 GPT-3 处理后的 CommonCrawl（300B token）与更新版 WebMath（72B token）预训练，再在 mathlib 抽取的 tactic 与 mix1 数据集上微调，使用 proofstep 目标和新提出的 proofsize 目标（用 11 个桶估计证明长度）引导最佳优先搜索。在 mathlib-train 上 8 轮迭代后，mathlib-valid pass@1 从 56.3% 升至 62.6%；在合成不等式生成器（按组合深度 ND 与表达式复杂度 NS 控制难度）生成的 5600 条命题上，专家迭代无需标准答案证明即可解出 ND=6 的高难度命题，而仅采样搜索在此难度为 0。报告还人工形式化 327 条练习题（miniF2F-curriculum），配合 synth-ineq 做课程学习，最终在 miniF2F-valid 达 47.3% pass@64（a=64）、miniF2F-test 达 36.6%，当时超过此前最好结果（Zheng et al., 2021 的 23.9%/24.6%），并在 mathlib 上超过 75% pass@64。

**阅读价值：**了解形式化定理证明中专家迭代与命题课程学习的方法细节，包括 proofsize 价值函数设计、数据去重与虚拟证明树构造、lean-gym 环境实现，以及用难度可控的合成命题验证课程学习有效性的实验范式，可复用于自动推理研究设计。

**证据与限制：**结果限于当时 Lean/mathlib 环境与 774M 模型，训练 θ9full 约需 2000 A100 天。报告自述主要局限是模型难以串联 2-3 步以上非平凡推理，生成的 cut 较浅，远不能稳定解决奥赛级难题；部分 IMO 适配题形式化为弱化版本；miniF2F-curriculum 中仅 100/327 条被解出，人工课程密度不足；模型规模扩展规律未系统研究。

[原文](https://arxiv.org/pdf/2202.01344)
