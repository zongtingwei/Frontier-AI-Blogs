---
article_id: a91f693ccfefbc443422
source_content_hash: 343e819f2c0df45eaf7fc768ab01fb006dccba4e7c4c32131ac5c6ec9676d843
generated_at: '2026-11-13T06:12:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3ea45c22a2143c
source_anchor: We demonstrate this effect in small models fine-tuned on datasets we
  constructed.
validation: schema, Chinese text, exact source anchor, source version
---

# 用干净数据稀释投毒微调数据，可能反而增强其效果

研究在小型开放权重模型和 MNIST 网络的构造数据实验中发现，单独使用时影响很小的投毒样本，与任务和格式相近但不含触发特征的干净样本混合后，可能形成更强的条件后门。作者将其称为 homeopathic learning，并用正则化回归解释：对照数据可能使模型将目标特征由训练任务转而关联到触发器，提示训练数据应结合混合后的上下文审查。

**阅读价值：**为数据审计、模型蒸馏和安全微调提供研究参考，尤其适合检查相似数据子集是否因提示差异产生条件行为。

**证据与限制：**实验未研究生产训练流水线，不能据此认定所有干净数据都会增强投毒；回归模型是解释性简化，文中发现的 Claude 轻微行为问题也未确认由该机制导致。

[原文](https://alignment.anthropic.com/2026/homeopathic-learning)
