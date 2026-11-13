---
article_id: cafc87444fd3659fca60
source_content_hash: 2ec7534c802f0f474305ce07c3c643f282e48271efff49c4239453d1b5b37cd6
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: Our approach is demonstrated on an object pushing task using a robotic
  arm.
validation: schema, Chinese text, exact source anchor, source version
---

# 通过动力学随机化将机器人控制从仿真迁移到现实

文章摘要针对仿真建模误差造成的现实迁移困难，提出在训练期间随机改变仿真器动力学，使策略适应多种动力学条件，包括明显偏离训练条件的情况。研究在机械臂推物任务上进行实体机器人验证：仅在仿真中训练的策略，部署后仍能从随机初始配置将物体推到目标位置，并保持相近表现。作者还报告了策略对较大标定误差的鲁棒性。

**阅读价值：**为减少实体机器人训练需求、设计仿真动力学扰动以及检验迁移鲁棒性提供实验思路。

**证据与限制：**验证范围是机械臂推物任务；摘要未提供成功率、误差范围或各随机化参数，不能直接推广到其他机器人和复杂操作任务。

[原文](https://openai.com/index/sim-to-real-transfer-of-robotic-control-with-dynamics-randomization)
