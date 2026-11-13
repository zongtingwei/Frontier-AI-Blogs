---
article_id: df4bf285848c6cddc998
source_content_hash: af423046360bf76255a931b1a3e4a173a7d90c0014c3b1c7e31806da4d1aad2a
generated_at: '2026-11-13T07:52:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c4ae0a508125d
source_anchor: The LOLA learning rule includes a term that accounts for the impact
  of one agent's policy
validation: schema, Chinese text, exact source anchor, source version
---

# 感知对手学习的策略学习

这篇摘要提出 LOLA，在策略更新中加入自身策略对其他智能体预期参数更新的影响项，以塑造对手学习。实验报告两个 LOLA 智能体在迭代囚徒困境中形成以牙还牙式合作，在重复猜硬币博弈中收敛至纳什均衡，并在囚徒困境循环赛中取得最高平均回报。研究还通过扩展策略梯度估计器，将方法用于采用循环策略与对手建模的网格世界社会困境。

**阅读价值：**为研究多智能体非平稳训练提供更新规则和多种博弈评估思路，便于区分合作、均衡收敛与对抗收益。

**证据与限制：**摘要未列出具体数值、对照配置或统计不确定性；抗利用与最高回报结论仅对应所述方法和实验，不能推广到所有对手。

[原文](https://openai.com/index/learning-with-opponent-learning-awareness)
