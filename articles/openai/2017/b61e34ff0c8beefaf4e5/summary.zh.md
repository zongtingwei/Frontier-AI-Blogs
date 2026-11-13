---
article_id: b61e34ff0c8beefaf4e5
source_content_hash: ef291bd9ee4e09523d9deeff798b2c2306111743ae20bdd854271e19ca7df4bd
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: Our threat model considers adversaries capable of introducing small
  perturbations to the raw input of the policy.
validation: schema, Chinese text, exact source anchor, source version
---

# 针对神经网络策略的对抗攻击

研究摘要将对抗样本攻击从分类任务扩展到强化学习中的神经网络策略，考察攻击者对策略原始输入施加小扰动时的测试表现。作者在白箱和黑箱设定下，对一类攻击进行跨任务、跨训练算法分析，报告所测策略均出现明显性能下降，即使扰动没有妨碍人类感知。

**阅读价值：**提示强化学习评估应覆盖观测输入遭到恶意扰动的情况，而不能仅以正常环境中的奖励表现判断策略可靠性。

**证据与限制：**威胁模型要求攻击者能够修改原始输入，研究只覆盖一类攻击及所测任务；摘要未给出扰动阈值、具体算法名单或下降幅度。

[原文](https://openai.com/index/adversarial-attacks-on-neural-network-policies)
