---
article_id: 8c8b67d910ad96cd3cec
source_content_hash: 7b1212fb3c1443d9b0c89bc53814ca0552ee23e537205fe5e07199dd42b170d6
generated_at: '2026-11-13T07:50:17+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1442c1ffb9df3f
source_anchor: At test time, the agent is evaluated on never-before-seen levels.
validation: schema, Chinese text, exact source anchor, source version
---

# 量化强化学习的泛化能力

文章介绍程序化生成关卡的 CoinRun，通过分离训练关卡与未见测试关卡，量化强化学习智能体的过拟合。官方实验显示，即使使用16000个训练关卡仍存在泛化差距，IMPALA-CNN比基线网络泛化更好；在固定500关卡设置下，正则化、数据增强、批归一化和环境随机性均有帮助，其中环境随机性的改善最突出。

**阅读价值：**为强化学习评测提供明确的训练测试划分，并给出固定关卡基准，可用于比较网络结构、训练数据规模和泛化改进方法。

**证据与限制：**结论来自所述程序化游戏和训练配置；不同环境仍可能严重过拟合，原文对更复杂任务的迁移仅表达预期，未提供验证结果。

[原文](https://openai.com/index/quantifying-generalization-in-reinforcement-learning)
