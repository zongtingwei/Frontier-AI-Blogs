---
article_id: 527fa4738dcd75e9f00a
source_content_hash: df185977fc9c3e45025b7a46a5c8d501bc6fb57ca49cb1e4e372e03af43e8bb0
generated_at: '2026-12-13T12:34:46+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: df185977fc9c3e45025b
source_anchor: how capable they are depends heavily on how they are connected to the
  robot
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:34:46+00:00'
  source_content_hash: df185977fc9c3e45025b7a46a5c8d501bc6fb57ca49cb1e4e372e03af43e8bb0
  reading_scope: full_text
---

# 语言模型机器人能力评测：Claude plays robotics

博客介绍 Anthropic 对多个语言模型在机器人控制上的系统评测，涵盖经典控制、四足与人形机器人（Unitree Go2 与 G1）、机械臂操作等场景，测试直接扭矩控制、Python 控制器编写、强化学习训练及监督预训练策略（含 MolmoAct VLA）四种接口。结果显示性能高度依赖控制接口抽象层级：直接低层控制大多失败（LIBERO 全任务成功率仅 0–5.5%），而配合预训练步态策略或简单定向工具（如 compass）时可完成简单导航与操作任务。新一代模型在从失败中迭代调整、监督预训练策略上进步明显，但存在空间记忆、自定位与开环规划等瓶颈。

**阅读价值：**了解语言模型在不同控制接口下机器人能力的具体评测方法与得分差异，可用于设计机器人能力评估、判断预训练策略与感知工具（如指针、罗盘）对模型表现的提升幅度，以及安全评估中考虑接入层级的影响。

**证据与限制：**评测基于 MuJoCo 仿真与少量真机探索，直接控制测试中暂停了模拟器以规避推理延迟（非实时）；多数实验单元仅约 35 次试验，结果噪声较大；真机试验次数少，结论为官方自报的阶段性观察，不构成对实际部署系统可靠性的保证。

[原文](https://www.anthropic.com/research/claude-plays-robotics)
