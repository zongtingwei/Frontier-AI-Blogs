---
article_id: 89f0a910005aad21eadb
source_content_hash: 3bfe71003d9ff4ddf86eb323d29041613fa3dcbae8c7bfe8ef225f36126aa0c5
generated_at: '2026-11-13T07:08:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 560bf0f90a7f89
source_anchor: Performance consistently improves with both data quantity and diversity.
validation: schema, Chinese text, exact source anchor, source version
---

# Activation Oracles：训练与评估通用神经激活解释模型

研究将目标模型的神经激活作为输入，训练 Activation Oracles 用自然语言回答相关问题，并以问答、分类和自监督上下文预测构建训练数据。官方报告，该方法在四项分布外审计任务中的三项达到或超过既有最佳方法，能够分析未经其训练覆盖的微调模型激活。数据消融显示，增加训练数据数量与多样性可改善表现，支持其作为机制可解释性方法的补充。

**阅读价值：**为研究者提供通过自然语言查询激活、探索隐藏知识与微调后异常行为的审计思路，并展示扩充训练数据这一可研究的改进方向。

**证据与限制：**该方法不揭示编码机制或计算算法，也不能穷尽激活信息；解释可能来自解释器自身推断甚至臆测，推理成本较高，且完整秘密提取评估未覆盖全部四个模型。

[原文](https://alignment.anthropic.com/2025/activation-oracles)
