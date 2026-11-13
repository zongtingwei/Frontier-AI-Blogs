---
article_id: 48d21f9a185c795960a1
source_content_hash: a1bdccc1717c8e21ddefbb54ad8c5050cedeb110afd77e3e7f0cebfdd5cb6d40
generated_at: '2026-11-13T15:45:58+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: a1bdccc1717c8e21ddef
source_anchor: To learn several skills at the same time, we propose to use Stochastic
  Neural Networks (SNNs),
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:58+00:00'
  source_content_hash: a1bdccc1717c8e21ddefbb54ad8c5050cedeb110afd77e3e7f0cebfdd5cb6d40
---

# 用随机神经网络学习可复用技能的分层强化学习

报告提出先在简单环境中用代理奖励学习多种技能，再冻结低层策略、为各个稀疏奖励任务训练高层管理策略的分层框架；随机神经网络将类别潜变量与观测作双线性整合，每条预训练轨迹固定一个潜变量，并用潜变量与质心位置之间的互信息奖励鼓励行为差异，两阶段均采用TRPO优化。Swimmer实验学习六种技能，单个随机网络使用与一个普通策略相同的预训练样本预算，双线性整合获得前进和后退技能的比例为80%，增加互信息奖励后达到100%；在四个迷宫及食物收集任务中，分层策略扩大探索范围并加快学习，互信息奖励在收集任务中提高平均回报并降低波动，但并非在所有迷宫中都有增益。主要学习曲线汇总五次预训练与各两次下游训练，共十次运行，附录还报告Snake上的迁移结果，以及Ant切换技能时因进入新技能不熟悉的状态而跌倒的失败，表明收益依赖预训练技能覆盖和切换稳定性。

**阅读价值：**提供共享网络学习技能库、用互信息减少技能重叠、再以时间抽象改善稀疏奖励探索的实现思路；消融与失败案例可用于设计技能多样性、迁移效率和切换鲁棒性的评估。

**证据与限制：**证据来自仿真控制任务，要求任务共享动作空间与机器人自身状态结构，代理奖励及互信息所用状态仍需领域选择。下游技能被冻结、切换间隔固定，高层策略仅使用切换时观测；部分预训练种子缺少关键动作而无法完成迷宫，未证明真实机器人或动态环境中的普适效果。

[原文](https://arxiv.org/pdf/1704.03012)
