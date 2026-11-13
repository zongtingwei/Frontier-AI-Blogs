---
article_id: aa725438d590ef1e5657
source_content_hash: 002e2c1b785f1e427c73326e9e723e2bac77f0a4d7fd0131d38949b8a82a3be9
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: Yet even these specialized algorithms can easily be broken by giving
  more computational firepower to the attacker.
validation: schema, Chinese text, exact source anchor, source version
---

# 用对抗样本攻击机器学习模型

文章解释对抗样本如何通过刻意设计的小幅输入扰动，诱使图像分类器和强化学习策略犯错，并讨论打印拍摄后仍有效的攻击实例。作者分析当时的对抗训练、防御蒸馏及梯度掩蔽，指出隐藏有用梯度并不等于消除错误分类区域，攻击者仍可借助替代模型迁移攻击。防御能否抵抗知晓其机制的自适应攻击者，是文章强调的核心问题。

**阅读价值：**帮助区分真正的鲁棒性与攻击难以优化造成的表面安全，为设计包含黑箱迁移和自适应攻击的评估提供参考。

**证据与限制：**防御效果判断属于文章发表时的研究范围；自动驾驶路牌风险是潜在情景，不能当成文中已验证的现实事故或攻击结果。

[原文](https://openai.com/index/attacking-machine-learning-with-adversarial-examples)
