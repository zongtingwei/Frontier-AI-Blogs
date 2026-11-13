---
article_id: 123becb44b2f0998fa07
source_content_hash: 41d8d3736da79ecb9a05c9fb37ad3723313909304ad4bd08a581ac2de9ea6859
generated_at: '2026-11-13T08:16:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5879855f85d9b3
source_anchor: we see features that fire for the same concept across many different
  languages.
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究进展：2024年1月

这篇研究简报汇总注意力叠加玩具模型、MNIST 字典学习，以及向八层和数十亿参数模型扩展可解释特征提取的初步结果，其中观察到跨语言激活的概念特征。文章还介绍用于恢复失活神经元的 Ghost Grads，以及用稀疏模型近似层间计算的尝试。通过跨层叠加和按激活幅度编码的反例，作者指出强制稀疏并不保证单义性，并列出开放问题与相关研究。

**阅读价值：**为机制可解释性研究提供选题和实验设计参考，尤其有助于区分可解释特征、真实内部机制及完整特征覆盖之间的证据差距。

**证据与限制：**内容明确属于初步实验和研究笔记；特征展示有选择偏差，尚未证明恢复了全部真实特征。原文另注明团队后来改变了对 Ghost Grads 的看法，不能将此处结论视为最终建议。

[原文](https://transformer-circuits.pub/2024/jan-update/index.html)
