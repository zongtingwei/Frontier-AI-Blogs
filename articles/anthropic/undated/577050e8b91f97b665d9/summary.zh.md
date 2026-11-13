---
article_id: 577050e8b91f97b665d9
source_content_hash: f35a0bc6fa4ba5b29d0755a8cb57aa2b1987d13bd1eb1975a1720dbc0b334f02
generated_at: '2026-11-13T08:12:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3849c63f9cbef3
source_anchor: Overfitting corresponds to storing data points, rather than features,
  in superposition.
validation: schema, Chinese text, exact source anchor, source version
---

# 叠加、记忆与双重下降

研究在有限数据上训练简单的 ReLU 输出重建模型，发现小数据条件下，模型会将训练样本以叠加方式存储；数据充足时，则转向表示可泛化的特征。两种策略转换期间出现测试误差先升后降的双重下降，且在不同隐藏维度下也能观察到。实验还表明，增加训练轮数会放大误差峰，提高权重衰减则可能消除它。

**阅读价值：**为理解记忆与泛化提供可视化的机制研究案例，也提示研究者联合考察数据量、模型维度、训练时长和正则化。

**证据与限制：**结论来自高度稀疏、归一化合成数据及简化模型，结果对优化设置敏感；作者明确未证实该解释能推广到真实神经网络。

[原文](https://transformer-circuits.pub/2023/toy-double-descent/index.html)
