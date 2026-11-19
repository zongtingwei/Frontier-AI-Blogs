---
article_id: 097954ff25f0833fadfc
source_content_hash: 93fb518dbe4289995ceda15b8cb59ad5d005aa9af6e750450e736074d248528f
generated_at: '2026-11-19T05:31:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 93fb518dbe4289995ced
source_anchor: Is Curiosity All You Need? On the Utility of
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:50+00:00'
  source_content_hash: 93fb518dbe4289995ceda15b8cb59ad5d005aa9af6e750450e736074d248528f
  reading_scope: full_text
---

# 好奇心是否足够？好奇心探索中涌现行为的利用价值（SelMo 技术报告）

报告提出 SelMo，一种基于好奇心（前向动力学模型预测误差作奖励）的 off-policy 自我激励探索方法，由世界模型与策略两条独立学习回路组成：世界模型以两层 MLP 实现并按预测误差用 tanh 缩放标注好奇心奖励，策略用 MPO 在 FIFO 策略回放上优化。实验在两个仿真连续控制域进行：9 DoF JACO 机械臂操作（含红蓝两个立方体，观测72维）和 20 DoF OP3 人形机器人运动（观测49维），单 actor 各训练 10 万回合。结果显示仅凭好奇心目标即可持续涌现可解释的多样行为，如抓取、举升、立方体平衡、双臂摆动步行、安全后跳、安全坐地等，行为随目标漂移而出现和消失。下游迁移实验在 JACO 的 lift_red 任务上，用 RHPO 分层框架将 5 个随机选取的 SelMo 策略快照（每100回合保存一个）作为固定辅助技能，发现取自 10K–30K 回合（mid/late 阶段）的快照带来与手工设计辅助奖励的 SAC-X 基线相当的提升。

**阅读价值：**说明好奇心探索除作为任务奖励或预训练外，还可通过简单的策略快照保留涌现行为，作为下游分层强化学习的辅助技能，可参考其 off-policy 好奇心实现与快照复用基线设计；报告附录给出两个仿真环境的完整状态/动作空间与超参数，便于复现。

**证据与限制：**结果均基于仿真（JACO 与 OP3 两个连续控制域），未涉及真实机器人；行为涌现的评估部分依赖视觉观察与单一随机种子时间线；快照选取按 early/mid/late 区间随机抽样，如何自动识别和保留有用技能在报告中仍是开放问题。

[原文](https://arxiv.org/pdf/2109.08603)
