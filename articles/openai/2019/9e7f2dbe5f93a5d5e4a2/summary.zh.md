---
article_id: 9e7f2dbe5f93a5d5e4a2
source_content_hash: 4c17524970a6dd8d45262060cdbd8402b33aac3da6afafeb60f8a9bfbc802be9
generated_at: '2026-11-13T15:09:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4c17524970a6dd8d4526
source_anchor: when there are less than 4,000 training levels
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:11+00:00'
  source_content_hash: 4c17524970a6dd8d45262060cdbd8402b33aac3da6afafeb60f8a9bfbc802be9
---

# CoinRun：量化强化学习中的泛化与过拟合（技术报告）

报告针对深度强化学习中训练与测试共用同一环境导致的过拟合问题，设计了程序化生成环境 CoinRun，通过将训练关卡与测试关卡显式分离来量化智能体的泛化能力。用 PPO 训练 256M 时间步后，报告发现当训练关卡少于约 4000 个时出现明显过拟合，16000 个关卡时仍可察觉，只有使用无上限的随机关卡集效果最好；例如 Nature-CNN 在 100 关训练集上测试通过率约 66.79%，而无上限关卡集时约 90.04%。架构对比显示 IMPALA-CNN 在所有训练集规模下测试表现均优于 Nature-CNN，更深的 IMPALA-Large 进一步提升泛化。报告还评估了正则化方法：L2 正则（最优权重 w=10^-4）、dropout（最优 p=0.1）、改进版 Cutout 数据增强、批归一化均能缩小泛化差距，其中数据增强、批归一化和 L2 组合略优于单一方法；通过 ε-greedy 动作选择和增大熵奖励引入随机性带来的泛化提升甚至超过上述正则化方法。报告还在 CoinRun-Platforms（2B 时间步训练，过拟合持续到约 4000 关卡）和 RandomMazes（即使训练 20000 关卡仍有明显泛化差距）上复现了类似结论，并指出需要记忆和循环（LSTM）的任务泛化更困难。

**阅读价值：**为强化学习泛化研究提供了 CoinRun、CoinRun-Platforms、RandomMazes 三个可量化过拟合的基准环境及实验协议（固定训练关卡集、零样本测试）；报告的具体数值可帮助研究者估算所需训练环境规模，并参考哪些架构（更深的残差 CNN）和正则化/随机化手段能缩小泛化差距。

**证据与限制：**结论基于报告自建的三个程序化环境与 PPO 算法，报告自己也指出随机性方法的收益会因环境动态是否本已随机而显著不同；正则化组合的增益幅度较小，ε-greedy 与高熵奖励与其他正则化手段组合时效果不佳的原因不明；LSTM 在需要记忆的任务上泛化较差的结论仅基于这三个环境的实证观察，报告声明是否适用更复杂环境留待未来验证。

[原文](https://arxiv.org/pdf/1812.02341)
