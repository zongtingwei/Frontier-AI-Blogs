---
article_id: 851d836ae8b11d1673d4
source_content_hash: e1650da35c363bb59eaeb880c558fb958b5d269787367b760448871d841205e7
generated_at: '2026-11-16T15:44:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e1650da35c363bb59eae
source_anchor: We propose a transfer frame- work for the scenario where the reward
  function changes between tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:53+00:00'
  source_content_hash: e1650da35c363bb59eaeb880c558fb958b5d269787367b760448871d841205e7
  reading_scope: full_text
---

# Successor Features用于强化学习迁移的技术报告（NIPS 2017）

该报告（arXiv:1606.05312，DeepMind，发表于NIPS 2017）提出一种强化学习迁移框架，针对奖励函数在任务间变化而环境动力学不变的情形。方法基于两个核心思想：一是successor features（SFs），把Dayan的successor representation推广到连续空间并支持函数逼近，将值函数表示为ψ^π(s,a)与任务权重向量w的内积，从而解耦环境动力学与奖励；二是generalized policy improvement（GPI，定理1），把Bellman策略改进定理从单一策略扩展到策略集合，通过对新任务上各旧最优策略值函数取最大贪心得到策略。定理2给出性能下界：跟随π的损失不超过2φmax·min_j‖wi−wj‖/(1−γ)+2ε/(1−γ)，形式化了“见过相似任务则表现好”的直觉，支持构建可复用技能库。实验方面，四房间连续导航域中奖励每20000步变化、共250个任务（权重均匀采样于[−1,1]^3），基于Q-learning的SFQL平均回报比PRQL高超过100%（PRQL本身比QL高约100%）；MuJoCo双关节机械臂reacher域中训练4个目标、测试8个未训练目标，基于DQN的SFDQN在测试任务上也接近各自DQN单独训练的归一化性能（30次运行，标准误差见图）。报告还分析了SFQL对φ̃中加入伪特征和噪声的鲁棒性，性能呈平缓退化。

**阅读价值：**可用于理解基于后继特征的跨任务迁移方法及其理论保证：定理1、2给出迁移策略的性能下界推导，可用于设计多任务RL中的策略复用与技能库选择（如按‖wi−wj‖阈值决定存储哪些ψ̃）；附录B给出SFQL、PRQL、QL完整伪代码与超参数选择过程（如10×10高斯基、σ=0.1、ε=0.15），附录C的消融实验可帮助区分GPI与解耦表示各自的贡献，适合作为实现SF类迁移算法的参考。

**证据与限制：**理论保证适用于奖励可写成φ(s,a,s0)ᵀw线性分解且环境动力学不变的任务族Mφ；性能界依赖φmax、任务权重距离和逼近误差ε，φ的选择直接决定界是否实用。实验限于四房间导航（线性近似、依赖任务切换信号）和12目标reacher域（4个训练任务、特征φ取自12个目标距离），均为小规模仿真，未在图像输入或真实机器人上验证。SFDQN假设环境提供当前任务one-hot向量w，部分实验用手工φ。PRQL与QL超参数基于有限网格搜索取最优配置，结果为30次运行均值。

[原文](https://arxiv.org/pdf/1606.05312)
