---
article_id: 2f2d250f7b2e219f5b56
source_content_hash: e83df3a5c651b4d103eb3a7df33c610cd593708bc5dfd4827c89eb31210cb4b6
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: We found that agents strongly overfit to small training sets in almost
  all environments.
validation: schema, Chinese text, exact source anchor, source version
---

# Procgen：评估强化学习泛化能力的程序化生成基准

文章介绍包含 16 个程序化生成环境的 Procgen Benchmark，通过分别生成训练与测试关卡，同时衡量强化学习的样本效率和泛化能力。官方使用 PPO 训练并测试不同关卡规模，发现小训练集普遍导致过拟合，部分环境需要多达一万个关卡才能弥合泛化差距。固定关卡顺序还可能制造训练进步的假象，而随机测试揭示智能体并未掌握整体关卡分布。

**阅读价值：**为设计强化学习评测提供具体参考：区分训练与未见关卡、改变训练集多样性，并避免只凭训练奖励判断技能掌握程度。

**证据与限制：**结果来自文中游戏环境及指定训练设置；开篇的 500–1000 关泛化观察不等于完全消除泛化差距，向更复杂任务推广仍属预期。

[原文](https://openai.com/index/procgen-benchmark)
