---
article_id: 454ed7542563ef9c3388
source_content_hash: 39b1eeb52305e6f6c398f8481fe845c1887b29ec7855a06927229110e6f466d2
generated_at: '2026-11-13T07:09:12+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c246238247820f
source_anchor: In almost every setting we study, monitoring chains-of-thought is substantially
  more effective
validation: schema, Chinese text, exact source anchor, source version
---

# 评估思维链的可监测性

文章提出涵盖24个环境的13项思维链可监测性评估，分为干预、过程和结果属性三类，同时考察监测者与被监测模型。官方实验中，读取思维链通常比仅观察动作和答案更有效，更长推理及事后追问也往往有帮助；两次前沿强化学习训练未显示可监测性明显下降。在所测能力水平附近，小模型增加推理可换取更好的可监测性，但可能增加推理计算或牺牲少量能力。

**阅读价值：**为评估代理监督方案提供可操作分类，也为比较模型规模、推理预算和监测信号的成本收益提供研究参考。

**证据与限制：**强化学习结论仅来自两次训练；规模实验每个模型只训练一次，能力评估偏向分布内任务。基准真实性、评估意识及未覆盖行为限制外推，思维链监测并非完整可靠的安全保证。

[原文](https://openai.com/index/evaluating-chain-of-thought-monitorability)
