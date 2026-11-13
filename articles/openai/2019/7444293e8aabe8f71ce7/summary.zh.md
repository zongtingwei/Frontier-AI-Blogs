---
article_id: 7444293e8aabe8f71ce7
source_content_hash: a0edd88da3ad19a078c3c2b476a08d4609e98f5d391602e7957133f497472b6d
generated_at: '2026-11-13T08:35:03+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d22ca92dcc104e
source_anchor: The present work evaluates 32 attacks of 5 different types against
  models adversarially trained
validation: schema, Chinese text, exact source anchor, source version
---

# 不同扰动类型之间的对抗鲁棒性迁移

研究考察深度神经网络对一种扰动的鲁棒性是否能迁移到其他扰动，在 ImageNet 的 100 类子集上，对经过对抗训练的模型实施了五类共 32 种攻击。结果表明，需要覆盖不同扰动幅度才能判断迁移情况，而对一种扰动的防御不一定改善其他类型的鲁棒性，有时还会使其下降，因此作者建议采用多类型、多幅度的防御评测。

**阅读价值：**可直接为对抗防御测试矩阵的设计提供参考，提醒评估者避免用单一攻击类型代表整体鲁棒性。

**证据与限制：**这是特定数据子集、训练模型和攻击集合上的实证结果；摘要未提供具体攻击清单、效果数值或对任意扰动的保证。

[原文](https://openai.com/index/transfer-of-adversarial-robustness-between-perturbation-types)
