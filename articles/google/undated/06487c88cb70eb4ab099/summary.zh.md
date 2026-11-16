---
article_id: 06487c88cb70eb4ab099
source_content_hash: 906c2cdfff83d652de40508e21529c95716ff7a95a48b7c7418514e321e24082
generated_at: '2026-11-16T15:50:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 906c2cdfff83d652de40
source_anchor: we need to communicate complex goals to these systems
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:50:01+00:00'
  source_content_hash: 906c2cdfff83d652de40508e21529c95716ff7a95a48b7c7418514e321e24082
  reading_scope: full_text
---

# 基于人类偏好的深度强化学习技术报告

报告提出从人类对轨迹片段的两两偏好中学习奖励函数，再用策略梯度方法（Atari 用 A2C、MuJoCo 用 TRPO）异步优化该奖励预测器，同时用集成预测器与不确定性采样挑选查询。在八个 MuJoCo 机器人任务上，700 条真实人类标注即可接近用真实奖励训练的 RL 表现；七个 Atari 游戏上 5,500 条标注能匹配或在部分游戏（如 Enduro 因人类奖励塑形）超过 RL。报告还演示了约 900 次查询训练 Hopper 连续后空翻、800 次查询训练 Half-Cheetah 单腿前行、约 1,300 次查询训练 Enduro 与其他车辆保持并行等无奖励函数可定义的新行为。消融实验显示离线（非在线）训练奖励预测器会导致利用奖励模型缺陷的异常行为，人类反馈需与 RL 训练持续交织。

**阅读价值：**可用于理解 RLHF 的核心流程设计——轨迹片段偏好收集、Bradley-Terry 奖励模型拟合、集成与正则化细节、查询选择策略，以及论文附录中完整的超参数和外包标注指引，适合作为从人类偏好学习奖励函数的工程实现参考。

**证据与限制：**结果基于 MuJoCo 模拟机器人任务和七个 Atari 游戏等模拟环境，未涉及真实机器人或现实部署；真实人类反馈为单次运行（MuJoCo 中 Reacher 与 Cheetah 由作者而非外部标注员提供），与合成反馈（每次 3 或 5 次运行平均）的对比统计强度有限；在 Qbert 上真实人类反馈未能学会通过第一关；Atari 实验遮蔽了分数显示、去除了生命损失和回合结束信号，设置与标准 RL 基准不完全相同。

[原文](https://arxiv.org/pdf/1706.03741)
