---
article_id: 270ad2059eb050cec410
source_content_hash: 4b273c090afb705d8818628c53f63022f86d9efa061ec32df8a957ef98e7e996
generated_at: '2026-11-16T11:12:25+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 4b273c090afb705d8818
source_anchor: An NPMP is a general-purpose motor control module that translates short-horizon
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:25+00:00'
  source_content_hash: 4b273c090afb705d8818628c53f63022f86d9efa061ec32df8a957ef98e7e996
  reading_scope: full_text
---

# 从运动控制到具身智能：NPMP 复用生物动作技能

神经概率运动基元（NPMP）通过模仿人或动物动作捕捉数据，将未来轨迹编码为运动意图，再由低层控制器输出动作；训练后可供高层控制器复用。该方法让仿真类人角色形成足球配合，并凭视觉搬箱、接抛球和完成迷宫任务。由人与狗数据训练的控制器还部署到 OP3 和 ANYmal B，实现摇杆控制行走及自然、稳健的运球。

**阅读价值：**为强化学习提供可复用运动先验，减少无结构试错，并把自然低层动作与团队协作、视觉操作和较长时程任务结合。

**证据与限制：**多项成果来自仿真；真实机器人证据限于文中所述平台与任务。动作更自然、稳定和节能不等于已证明广泛环境或各类机器人上的全面安全性。

[原文](https://deepmind.google/blog/from-motor-control-to-embodied-intelligence)
