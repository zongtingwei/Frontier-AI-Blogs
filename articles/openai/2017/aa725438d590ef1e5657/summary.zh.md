---
article_id: aa725438d590ef1e5657
source_content_hash: 400eb9492ede238cb01d06ca583533dbdcfe41ad6f91c61504e719e7882287c5
generated_at: '2026-12-18T01:57:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 400eb9492ede238cb01d
source_anchor: adversarial examples can be printed out on standard paper then photographed
  with a standard smartphone, and still fool
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:33+00:00'
  source_content_hash: 400eb9492ede238cb01d06ca583533dbdcfe41ad6f91c61504e719e7882287c5
  reading_scope: full_text
---

# 对抗样本如何攻击机器学习模型及其防御难题

博客介绍对抗样本是攻击者特意构造的输入，可使机器学习模型出错，如给熊猫图片加扰动后以高置信度被识别为长臂猿。博客当时引用研究称对抗样本可打印在纸上并用普通手机拍摄后仍欺骗分类器，也可攻击DQN、TRPO、A3C等常用强化学习算法。文中说明两类当时有效的防御（对抗训练、防御性蒸馏）以及梯度掩蔽为何失败：攻击者可训练替代模型迁移攻击。

**阅读价值：**帮助读者理解对抗样本在不同媒介（图像、物理打印、强化学习智能体）中的攻击机制，以及为何传统方法如权重衰减和dropout不构成有效防御；cleverhans开源库可用于测试自己模型的脆弱性，对抗训练有开源实现和教程。

**证据与限制：**博客关于攻击效果、可打印攻击和RL算法脆弱性的表述均引用当时已发表研究，属于实验环境结果；文中明确指出所有已测试防御均非自适应、可能被更强的攻击者绕过，对防御有效性的结论限定于当时方法。

[原文](https://openai.com/index/attacking-machine-learning-with-adversarial-examples)
