---
article_id: 8c8b67d910ad96cd3cec
source_content_hash: 740096c4d7661922897055a9dd73513e68aa85be196f26b4c0bfd9089f1aadcf
generated_at: '2026-12-19T06:33:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 740096c4d76619228970
source_anchor: We discovered substantial overﬁtting occurs when there are less than
  4,000 training levels.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:31+00:00'
  source_content_hash: 740096c4d7661922897055a9dd73513e68aa85be196f26b4c0bfd9089f1aadcf
  reading_scope: full_text
---

# CoinRun：量化强化学习智能体的泛化能力

博客介绍 OpenAI 发布的 CoinRun 训练环境，用于度量强化学习智能体将经验迁移到新关卡的能力。实验用 PPO 训练 9 个智能体，训练集从 100 到 16,000 关不等，另有一个不限关卡数的智能体；结果显示训练关卡少于 4,000 时过拟合明显，16,000 关时仍存在过拟合。在固定 500 关的基准上，L2 正则、Dropout、数据增强和批归一化均缩小泛化差距，其中环境随机性带来的改进最大；博客还介绍了 CoinRun-Platforms 和 RandomMazes 两个补充环境，其中 RandomMazes 即使 20,000 关训练仍存在明显泛化差距。

**阅读价值：**可用于按 500 关固定训练集评估自己的 RL 方法的测试期表现，并据此比较不同正则化与网络架构（Nature-CNN 与 IMPALA-CNN）对泛化的影响。

**证据与限制：**结论基于 CoinRun、CoinRun-Platforms 和 RandomMazes 等程序生成环境与 PPO 训练结果，博客称在此环境中发现正则化方法有效，但对更复杂环境仅属参考，未验证真实任务效果。

[原文](https://openai.com/index/quantifying-generalization-in-reinforcement-learning)
