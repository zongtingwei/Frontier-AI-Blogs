---
article_id: 832998d807cf06688ef1
source_content_hash: adbc5b4e4b29147773c61f09d3f14517e87cc4958420b0889ea0f4721f167e72
generated_at: '2026-11-16T15:45:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: adbc5b4e4b29147773c6
source_anchor: policies learned using InRL can overfit to the other agents’ policies
  during training
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:12+00:00'
  source_content_hash: adbc5b4e4b29147773c61f09d3f14517e87cc4958420b0889ea0f4721f167e72
  reading_scope: full_text
---

# DeepMind PSRO 报告：统一博弈论方法的多智能体强化学习与联合策略相关性分析

报告提出多智能体强化学习的统一博弈论框架。作者首先观察到独立强化学习（InRL）训练的策略会过拟合其他智能体的策略，并提出联合策略相关性（JPC）指标量化该效应：在 Laser Tag gridworld 的 small2 地图上，InRL 策略与其他独立训练策略搭配时平均损失 34.2% 奖励，地图越大、部分可观测性越强损失越严重（small4 达 71.7%）。核心算法为策略空间响应预言机（PSRO）：用深度强化学习（Reactor）计算对对手元策略混合的近似最优响应，再用经验博弈论分析（EGTA）求解元策略，可泛化 InRL、迭代最优响应、double oracle 和虚拟博弈等已有算法；元策略求解器测试了 regret matching、Hedge 和新提出的投影复制动态（PRD），并引入探索参数 γ 保证策略混合的完全支撑。并行版本 Deep Cognitive Hierarchy（DCH）采用解耦元求解器（decoupled PRD、decoupled regret matching、Exp3），将空间复杂度从 K^n 降到 O(n²K²)。实验在部分可观测 gridworld 协同游戏（Laser Tag、Gathering、Pathfind）和 Leduc Poker（2 和 3 人、使用更难的非法动作惩罚变体）上进行：DCH 将 Laser Tag 的 JPC 损失降低 28.7%–56.7%；Leduc 中 PSRO/DCH 起始收敛快于 NFSP，对固定对手（random、cfr500）的剥削性成绩更好，但 NFSP 在后期达到更低的 NashConv 可利用度；元策略在执行期明显优于只用单个最高层策略。

**阅读价值：**可用于理解 MARL 中策略过拟合的量化方法（JPC 矩阵）与 PSRO/DCH 算法设计，为选择元策略求解器、探索参数 γ 和层级数等超参提供实验依据（如 γ=0.4 最优 NashConv、level 5 与 level 10 降 JPC 效果相近），也可作为将 double oracle、虚拟博弈等经典算法纳入统一框架的理论参考。

**证据与限制：**结果限于报告测试的两个环境族：小规模 gridworld 协同游戏和 Leduc Poker（且 poker 使用比以往更难的非法动作变体，CFR 与可利用度在原始游戏上另行计算）；JPC 问题在 Gathering 和 Pathfind 中未观察到；DCH 是对 PSRO 的近似，异步更新导致两玩家 Leduc 收敛精度受限；元求解器效果因任务而异，结论不保证推广到其他博弈或大规模环境。

[原文](https://arxiv.org/pdf/1711.00832)
