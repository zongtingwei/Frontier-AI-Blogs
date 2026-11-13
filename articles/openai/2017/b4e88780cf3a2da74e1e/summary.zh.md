---
article_id: b4e88780cf3a2da74e1e
source_content_hash: c96ddd4e0c6e3c5dc5a1a21e0c4613214f73d2c0023a3b57df0530010d897a3a
generated_at: '2026-11-13T15:46:00+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c96ddd4e0c6e3c5dc5a1
source_anchor: We then fine-tune the master policy on the obstacle course task.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:00+00:00'
  source_content_hash: c96ddd4e0c6e3c5dc5a1a21e0c4613214f73d2c0023a3b57df0530010d897a3a
---

# 共享层级元学习：用可复用子策略加速新任务适应

报告提出共享层级元学习方法MLSH，将跨任务知识表示为多个持续执行若干时间步的底层子策略，由任务专属主策略低频选择；学习目标是提高新任务整个适应过程的累计回报，训练时反复抽取任务并重置主策略，先固定子策略进行预热，再联合更新两层策略，测试时固定底层、仅训练主策略。实验使用PPO，在二维移动、四房间导航及MuJoCo物理环境中比较共享策略、从头训练和移除预热等基线，观察到指向不同目标的移动技能、四足机器人方向技能及人形机器人行走与爬行技能，时间尺度消融表明持续执行子策略对该方法的表现十分关键。未见的行走—爬行组合任务中，报告列出的回报为MLSH迁移14333、共享策略迁移6055、单策略−643，稀疏奖励障碍任务也显示迁移收益；但后者周期性重置机器人关节以防摔倒，算法实际优化的是近似目标，并假设预热可使主策略接近最优，因此结果支持特定仿真设置中的迁移价值，不能视为真实机器人可靠性或普遍最优性的证明。

**阅读价值：**为需要重复学习相关控制任务的研究提供层级策略设计与训练参考：通过固定可复用技能、重新学习技能选择，缩短高层决策时域，并用新任务适应曲线检验共享技能是否真正减少交互需求。

**证据与限制：**所给版本标注为ICLR 2018审稿中，实验属于仿真评估；方法未直接优化完整元学习目标，依赖预热与联合更新长度等选择。Option Critic与MLSH使用不同底层学习算法，报告因此避免直接比较二者；障碍任务的人工关节重置也限制了结果外推。

[原文](https://arxiv.org/pdf/1710.09767)
