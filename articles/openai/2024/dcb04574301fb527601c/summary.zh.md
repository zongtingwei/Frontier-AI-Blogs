---
article_id: dcb04574301fb527601c
source_content_hash: 0b4ef7745957371dedf3a6930dd212398775b84085f5e759f6b755d64d94f176
generated_at: '2026-11-13T07:38:19+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 31896840c801d0
source_anchor: In our experiments, RBR-trained models demonstrated safety performance
  comparable to those trained with human feedback.
validation: schema, Chinese text, exact source anchor, source version
---

# 用基于规则的奖励改善模型安全行为

文章介绍基于规则的奖励 RBR：把期望行为拆成可评分的命题，由固定语言模型评分，再用少量样本拟合线性奖励，与有用性奖励共同参与强化学习。官方实验报告，该方法达到与人类反馈训练相近的安全表现，减少对安全请求的误拒，且未损害常见能力基准指标。文章强调规则便于随政策更新，但主观质量判断仍可结合人类反馈。

**阅读价值：**为将明确的安全规范转化为训练信号、同时评估安全拒绝与正常响应的权衡提供方法参考。

**证据与限制：**结果来自文中实验，不能保证所有场景安全；评分模型可能传递偏差，主观任务较难规则化，文中还计划开展更广泛消融与人类评估。

[原文](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards)
