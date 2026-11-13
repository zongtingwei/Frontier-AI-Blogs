---
article_id: 69dcd4141a73ff97c0fd
source_content_hash: df2c73af2a81f7e6e48ae024b08034828edfaa7766d3318438b5af700dfe101e
generated_at: '2026-11-13T07:49:57+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c3934a80f929b6
source_anchor: ADR starts with a single, nonrandomized environment, wherein a neural
  network learns to solve Rubik’s Cube.
validation: schema, Chinese text, exact source anchor, source version
---

# 用机器人手解魔方

文章介绍将完全在仿真中训练的神经网络迁移到真实机器人手，利用强化学习控制操作，并由 Kociemba 算法选择解题步骤。自动域随机化 ADR 随学习进展扩大物理和视觉参数变化范围，使系统适应现实差异及部分未见扰动。官方报告，需要 15 次面旋转的较简单打乱成功率为 60%，需要 26 次的最难打乱为 20%；关于快速适应的系统性分析另在仿真中完成。

**阅读价值：**为灵巧操作的仿真到现实迁移提供自动扩展训练分布的思路，并展示如何分别评估完整任务成功率、扰动鲁棒性与适应过程。

**证据与限制：**系统仍可能掉落魔方或超时；解题步骤由专门算法提供，不能归为神经网络独立学会规划，仿真适应实验也不等于通用机器人能力验证。

[原文](https://openai.com/index/solving-rubiks-cube)
