---
article_id: 736f483632754f879776
source_content_hash: 3751f2252c6a0e06ca8aa2cae24b3a75cdcd0828c4b07313b9861598996453a9
generated_at: '2026-11-13T08:08:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 7d8bf8bae449bd
source_anchor: We find attention heads whose QK matrix rotates one counting manifold
  to align it with the other
validation: schema, Chinese text, exact source anchor, source version
---

# 当模型操纵流形：计数任务的几何机制

研究以 Claude 3.5 Haiku 的定宽文本换行为案例，结合稀疏特征、归因图和几何分析，追踪字符计数、行宽估计与换行决策。作者发现，计数由低维空间中的弯曲流形表示，多个注意力头协同构造并变换这些表示，再结合下一词长度判断是否换行。定向干预、消融及特殊字符造成的“视觉错觉”为机制解释提供支持，也展示了离散特征与连续几何描述的互补性。

**阅读价值：**为机制可解释性研究提供从特征发现、合成数据分析到因果干预的具体范例；几何视角有助于简化大量特征及交互构成的解释。

**证据与限制：**主要结论来自单一模型的特定任务；跨行聚合行宽、多 token 词及不确定性处理仍未完整解释。生物感知类比不等于机制相同，几何分析也尚非通用自动化方法。

[原文](https://transformer-circuits.pub/2025/linebreaks/index.html)
