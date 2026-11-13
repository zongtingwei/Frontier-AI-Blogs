---
article_id: 585dc2f254f33577bc24
source_content_hash: 52e1c545a986390cf368fab23338e1c4caa6df3c0a7b59c154ed616f584419a5
generated_at: '2026-11-13T15:10:30+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 52e1c545a986390cf368
source_anchor: we propose to standardize constrained RL as the main formalism for
  safe exploration
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:10:30+00:00'
  source_content_hash: 52e1c545a986390cf368fab23338e1c4caa6df3c0a7b59c154ed616f584419a5
---

# Safety Gym：面向深度强化学习安全探索的约束式基准评测报告

报告提出将约束强化学习（constrained RL）标准化为安全探索的主要形式化框架，主张安全规格应与任务性能规格分离，用代价函数和阈值表达安全约束，并以约束马尔可夫决策过程（CMDP）为理论基础。报告同时发布 Safety Gym 基准套件：基于 OpenAI Gym 接口和 MuJoCo 模拟器构建，包含 3 种机器人（Point、Car、Doggo）、3 类任务（Goal、Button、Push）和 3 个难度级别，共 18 个带约束的高维连续控制环境外加 9 个无约束调试环境；环境布局在每回合随机化，以要求智能体具备泛化能力。报告推荐以最终策略的任务回报、约束满足情况和训练全程的平均代价率（cost rate）三项指标评测算法。实验以 TRPO、PPO 及其 Lagrangian 约束版本和 CPO 为基线，统一代价阈值 d=25、回合长度 1000，每个环境跑 3 个随机种子。结果显示无约束算法靠不安全行为获得高回报，说明任务与安全存在真实权衡；Lagrangian 方法基本能维持约束，而在 SG18 上 CPO 归一化约束违反为 0.593，未能可靠满足约束，与 Achiam 等人 2017 年的结论相反。在 Doggo 四足机器人上，无约束 RL 能学会复杂运动但受测约束算法难以学出安全运动策略。

**阅读价值：**可作为安全强化学习研究的基准环境与评测协议参考：研究者可复用其环境构建工具、SG6/SG18 环境组合和归一化指标定义来对比约束 RL 算法；报告中关于安全规格应与任务奖励分离、以代价率度量训练全程安全遗憾的论证，也可作为方法设计依据。

**证据与限制：**结论基于 MuJoCo 仿真环境与 3 个随机种子的实验，报告自述超参数为人工调优、不代表各算法类最优性能；CPO 实现省略了原论文的学习失败预测器，且 Doggo 等部分设置上受测算法均未成功，结果不外推到真实机器人或更广的算法集合。

[原文](https://cdn.openai.com/safexp-short.pdf)
