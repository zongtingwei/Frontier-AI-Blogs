---
article_id: 437bd0f997e53e3f8d49
source_content_hash: 90d1e55e9aa09b51e2cb3ab3f8044f75001283ea286bbbef077893d7ec159b5a
generated_at: '2026-11-13T07:45:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: faec2119e898da
source_anchor: the per-dimension normalizers in the Adam optimizer are to blame for
  the effect.
validation: schema, Chinese text, exact source anchor, source version
---

# Transformer 残差流中的特殊基方向

这篇摘要讨论 Transformer 残差流的坐标方向为何在实践中具有特殊意义，尽管理论上它们应与随机方向没有区别。研究暂时将这种基方向对齐现象归因于 Adam 优化器的逐维归一化，并报告排除了层归一化与有限精度浮点计算这两个候选来源。

**阅读价值：**为研究残差流表示和坐标对齐现象提供优化器层面的参考假设，并提示区分架构性质与训练过程的影响。

**证据与限制：**输入仅包含摘要，没有实验设置或定量结果；对 Adam 的归因被明确表述为暂定结论。

[原文](https://www.anthropic.com/research/privileged-bases-in-the-transformer-residual-stream)
