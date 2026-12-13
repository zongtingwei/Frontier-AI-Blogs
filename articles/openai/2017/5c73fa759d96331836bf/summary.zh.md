---
article_id: 5c73fa759d96331836bf
source_content_hash: 7aa81fbe91c41b99dc567ff286611ad268f4c0b6b09173db8788643703bad821
generated_at: '2026-12-13T13:05:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7aa81fbe91c41b99dc56
source_anchor: we propose a novel objective function that enables multiple epochs
  of minibatch updates
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:23+00:00'
  source_content_hash: 7aa81fbe91c41b99dc567ff286611ad268f4c0b6b09173db8788643703bad821
  reading_scope: full_text
---

# PPO（Proximal Policy Optimization）算法技术报告

报告由 John Schulman 等 OpenAI 作者提出近端策略优化（PPO）系列策略梯度方法，核心是用截断概率比的替代目标函数 LCLIP，对概率比 rt(θ) 在区间 [1−ε, 1+ε]（如 ε=0.2）内截断并取截断与非截断目标的最小值，形成策略性能的悲观下界，从而允许对同一批采样数据做多轮 minibatch 随机梯度更新，而普通策略梯度方法每份样本只更新一次。报告还给出自适应 KL 惩罚系数作为替代方案，并定义了结合价值函数误差与熵奖励的完整目标及使用截断 GAE 的 actor-critic 算法流程。实验方面，在 7 个 MuJoCo 连续控制任务上（各 100 万时间步、21 次运行平均归一化得分），无截断无惩罚版本得分为 -0.39，截断 ε=0.2 得分最高为 0.82，优于固定与自适应 KL 惩罚；PPO 在几乎所有连续控制环境上优于 TRPO、CEM、A2C 等对比方法，并在 Roboschool 3D 人形机器人跑动、转向与起身任务上展示了效果；在 49 个 Atari 游戏上按全程平均奖励 PPO 赢 30 局、ACER 赢 18 局、A2C 赢 1 局，按最后 100 集平均奖励 ACER 赢 28 局、PPO 赢 19 局。报告结论称 PPO 具有信赖域方法的稳定性与可靠性，实现更简单，兼容策略与价值函数参数共享等更一般设置，且对普通策略梯度实现只需改动少量代码。

**阅读价值：**可直接用于实现或复现 PPO：报告给出截断替代目标的推导、自适应 KL 惩罚的更新规则、actor-critic 伪代码，以及 MuJoCo、Roboschool 和 Atari 三组实验的完整超参数表（如 T=2048、10 个 epoch、γ=0.99、λ=0.95 等），便于选择超参数与对比基线设置。

**证据与限制：**结果为报告作者在 2017 年特定基准（MuJoCo -v1 任务、Roboschool、当时的 49 个 Atari 游戏）上的经验比较，样本复杂度优势为经验性结论；KL 惩罚在其实验中表现劣于截断目标，但该比较限于所测任务与超参范围；Atari 对比中不同指标下 PPO 与 ACER 各有胜负，报告未涉及后续环境或更大规模应用。

[原文](https://arxiv.org/pdf/1707.06347)
