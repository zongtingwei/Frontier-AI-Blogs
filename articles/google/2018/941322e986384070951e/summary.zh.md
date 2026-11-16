---
article_id: 941322e986384070951e
source_content_hash: 5c534d3306ab561826e81969044f3a36a0e4a0042628ab651c65ea8986c50b25
generated_at: '2026-11-16T15:44:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5c534d3306ab561826e8
source_anchor: When applied to 57 games on the Atari 2600 environment over 200 million
  frames, our algorithm achieved a new state-of-the-art performance.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:54+00:00'
  source_content_hash: 5c534d3306ab561826e81969044f3a36a0e4a0042628ab651c65ea8986c50b25
  reading_scope: full_text
---

# Meta-Gradient Reinforcement Learning：在线元学习回报函数的技术报告

报告由 DeepMind 的 Zhongwen Xu、Hado van Hasselt 和 David Silver 撰写，提出一种基于梯度的元学习方法：将回报函数（如折扣因子 γ 和自举参数 λ）视为带可调元参数 η 的参数化函数，在智能体与环境交互的同时在线更新。方法基于在线交叉验证：先在第一段经验上施加 RL 更新得到 θ'，再在后续独立经验上用固定元参数 η' 的可微元目标（预测任务用 MSE、控制任务用策略梯度目标）衡量 θ' 性能，通过链式法则和累积 trace 近似计算元梯度并用 SGD/ADAM 更新 η。为应对回报函数的非平稳性，报告将 η 的嵌入作为价值函数和策略的额外输入（类似 UVFA）。Atari 2600 实验基于 IMPALA 框架与深度 ResNet，训练 200M 帧后评测 57 个游戏：元学习 γ 得到 human starts 中位人归一化分数 267.9%（元学习 γ、λ 时达 292.9%），高于基线 IMPALA 的 144.4%（γ=0.99），也高于 Rainbow 的 153%；no-op 协议下元学习 γ、λ 达 287.6%。元梯度更新引入约 35% 额外计算开销，运行速度约 13k 环境步/秒（基线约 20k）。消融显示去掉 η 嵌入输入时分数降至 183%。两个马尔可夫奖励过程的演示还表明该算法能学到逐状态交替取高/低值的 γ 或 λ。

**阅读价值：**展示了将超参数（折扣因子、自举参数）作为可微元参数在线元学习的完整推导与实现细节（含 V-trace 离策略修正、自动微分、经验复用），可用于在分布式 actor-critic 智能体中减少手工调参并提升 Atari 类基准性能；附录中的超参数表和逐游戏对比可作为复现或方法对比参考。

**证据与限制：**结果限于 Atari 2600 单任务设定，采用每游戏单独训练的 IMPALA experts 模式，未使用 population-based training；元学习超参数仅在六个游戏上调出并固定；与 Rainbow 的比较存在网络架构深度等多方面差异，不能归因于单一因素；个别游戏相对基线出现负收益（如 skiing、qbert、alien）；约 35% 计算开销与运行速度下降是实际部署的代价；报告标注为 Preprint、Work in progress。

[原文](https://arxiv.org/pdf/1805.09801)
