# 不同扰动类型之间的对抗鲁棒性迁移

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-05-03

研究考察深度神经网络对一种扰动的鲁棒性是否能迁移到其他扰动，在 ImageNet 的 100 类子集上，对经过对抗训练的模型实施了五类共 32 种攻击。结果表明，需要覆盖不同扰动幅度才能判断迁移情况，而对一种扰动的防御不一定改善其他类型的鲁棒性，有时还会使其下降，因此作者建议采用多类型、多幅度的防御评测。

### 用途

可直接为对抗防御测试矩阵的设计提供参考，提醒评估者避免用单一攻击类型代表整体鲁棒性。

### 证据与限制

这是特定数据子集、训练模型和攻击集合上的实证结果；摘要未提供具体攻击清单、效果数值或对任意扰动的保证。

[原文](https://openai.com/index/transfer-of-adversarial-robustness-between-perturbation-types)
