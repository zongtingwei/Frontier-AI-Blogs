---
article_id: d34e0964e080c8c60e4b
source_content_hash: 7e86f2a7a05a482ab8d3c3f293d510334e63d4a2136f8a17596f80920a6dfcee
generated_at: '2026-11-13T07:43:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d545084ce42c7a
source_anchor: We use the Eigenvalue-corrected Kronecker-Factored Approximate Curvature
  (EK-FAC) approximation to scale influence functions
validation: schema, Chinese text, exact source anchor, source version
---

# 利用影响函数研究大语言模型的泛化

这篇研究摘要介绍利用 EK‑FAC 近似，将影响函数扩展到最多 520 亿参数的语言模型，以估计加入某段训练序列后参数及输出会如何变化。实验报告，其逆 Hessian 向量积计算比传统估计方法快数个数量级，同时保持相近准确性，并探索 TF‑IDF 筛选和查询批处理来降低梯度计算成本。研究考察多种泛化现象，也发现关键短语顺序翻转时，影响会衰减至接近零。

**阅读价值：**为训练数据归因和泛化研究提供方法参考，特别适合关注大模型影响估计的计算可行性及其对顺序变化的敏感性。

**证据与限制：**提供的内容仅为摘要，缺少完整实验设置、误差分析和案例；影响函数是近似反事实估计，不能直接等同于实际增删训练数据并重新训练的结果。

[原文](https://www.anthropic.com/research/studying-large-language-model-generalization-with-influence-functions)
