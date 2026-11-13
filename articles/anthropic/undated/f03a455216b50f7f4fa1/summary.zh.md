---
article_id: f03a455216b50f7f4fa1
source_content_hash: 0aaf269ef184a6410ca0777367b28e90b64f1b8777cba2fab457b0dd3bf86296
generated_at: '2026-11-13T07:56:15+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 5099e37d2c1e82
source_anchor: SoLU with LayerNorm appears to achieve competitive ML and training
  performance compared to a standard transformer.
validation: schema, Chinese text, exact source anchor, source version
---

# Softmax 线性单元：通过架构设计改善神经元可解释性

研究提出 SoLU 激活函数，并在其后加入 LayerNorm，使所测 Transformer 的损失与下游表现大致保持基线水平。随机盲评中，一至四十层模型里可被快速提出合理解释的 MLP 神经元比例由约 35% 升至 60%，但六十四层模型的增益明显减弱。研究还发现 LayerNorm 可能恢复被压低的分布式特征，说明更多神经元容易理解并不意味着消除了特征叠加。

**阅读价值：**为面向机制可解释性的架构设计提供概念验证，并提供研究 MLP 早层词元识别、中层抽象概念和晚层输出转换的探索线索。

**证据与限制：**人工快速判断不等于严格验证，且缺少系统性负例检查；结果限于特定架构和数据，更大模型上的收益不确定，隐藏特征仍可能妨碍整体机制理解。

[原文](https://transformer-circuits.pub/2022/solu/index.html)
