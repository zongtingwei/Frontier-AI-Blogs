---
article_id: 6e4d7f671e0f7a009d20
source_content_hash: e6b7fa63b34dc2ced0f47b71d39eba9647f15f5a4bb4f06583470e48eb6b2c32
generated_at: '2026-11-13T08:08:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 7d8bf8bae449bd
source_anchor: The non-vanilla variants perform pretty similarly on our evaluations
validation: schema, Chinese text, exact source anchor, source version
---

# 神经网络电路研究更新：2024 年 8 月

这篇研究更新提出两类自动可解释性评测：让 Claude 根据激活示例判断对比提示中哪一个激活特征，以及查询示例对应哪一个特征。作者据此比较六种稀疏自编码器，发现非基础版本整体优于标准 L1 版本，但彼此差异难以可靠区分。另一组初步实验通过注入特征解码向量让模型解释特征，对早层简单概念较有效，对复杂概念和较大模型则更不稳定。

**阅读价值：**为 SAE 研究提供超越稀疏度与重构误差的语义评估思路，并展示特征注入解释可作为其他方法的补充。

**证据与限制：**作者明确将结果定位为初步实验；评测只覆盖可解释性的部分含义，依赖 Claude 判断。外部方法未严格复现原设置，JumpReLU 的复现差异未解决，注入解释对尺度敏感。

[原文](https://transformer-circuits.pub/2024/august-update/index.html)
