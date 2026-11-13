---
article_id: c23fd24e1cf8ad7361de
source_content_hash: 446dc6f6613ba02fe515d35a00df423cc1bf95fdb8ddc5febd6d8d8c3f8df383
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: We also provide a standardized method of comparing algorithms and how
  well they avoid costly mistakes while learning.
validation: schema, Chinese text, exact source anchor, source version
---

# Safety Gym：衡量强化学习中的安全探索

文章介绍 Safety Gym，以独立于任务奖励的成本函数和约束，评估智能体在学习过程中避免危险行为的能力。基准包含三种机器人、三类任务及两档难度，并比较普通强化学习、拉格朗日惩罚方法和 CPO；初步结果显示，最难环境对当时方法仍具挑战，拉格朗日方法表现优于 CPO。评估同时关注任务回报、每回合成本与整个训练过程的平均成本。

**阅读价值：**为安全探索实验提供环境、算法基线和评价维度，尤其适合研究如何同时报告任务收益与训练期间的违规成本。

**证据与限制：**这里的安全主要由模拟环境中的碰撞等成本定义，不能等同于真实系统安全保证；算法排序属于该基准的初步结果。

[原文](https://openai.com/index/safety-gym)
