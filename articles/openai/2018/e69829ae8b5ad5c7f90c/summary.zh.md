---
article_id: e69829ae8b5ad5c7f90c
source_content_hash: 38d078ca2ec3826e3a0da31f4300ab92d017d573256ace60209c7d4eefaba8d0
generated_at: '2026-11-13T15:09:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 38d078ca2ec3826e3a0d
source_anchor: The tasks include pushing, sliding and pick & place with a Fetch robotic
  arm
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:15+00:00'
  source_content_hash: 38d078ca2ec3826e3a0da31f4300ab92d017d573256ace60209c7d4eefaba8d0
---

# OpenAI 多目标强化学习技术报告：机器人环境套件与 DDPG+HER 基准

该技术报告是 OpenAI 于 2018 年发布的多目标强化学习（Multi-Goal RL）技术报告，介绍了一套集成于 OpenAI Gym、基于 MuJoCo 仿真的连续控制任务套件。环境包括基于 7 自由度 Fetch 机械臂的四个任务（FetchReach、FetchPush、FetchSlide、FetchPickAndPlace），以及基于 24 关节 Shadow Dexterous Hand 的四个灵巧手任务（HandReach、HandManipulateBlock、HandManipulateEgg、HandManipulatePen），后者含旋转与全目标等多种难度变体。所有任务使用稀疏二元奖励，目标通过 desired_goal 与 achieved_goal 等字典形式给出，并新增 gym.GoalEnv 接口，暴露可重算奖励的函数以支持 HER 式目标替换。基准评测比较 DDPG 与 DDPG+HER 在稀疏和稠密奖励下的表现：FetchReach 各配置均可解；其余 Fetch 与手部任务中 DDPG+HER 显著优于纯 DDPG，且稀疏奖励配合 HER 效果最好，纯 DDPG 基线在手部任务上常无法学出有效策略。训练在单机 19 个 CPU 核上进行，Fetch 任务与 HandReach 训练 50 epochs（约 4.75·10^6 步），其余手部操控任务训练 200 epochs（约 38·10^6 步），结果以 5 个随机种子的中位测试成功率和四分位距报告。报告第二部分提出一系列研究问题，包括自动后见目标生成、无偏 HER、HER 与分层 RL 结合、多步返回、目标网络更新频率等，并说明 HandManipulatePen 尤其困难，HER 也未能完全解决。

**阅读价值：**为多目标 RL 与 HER 研究提供了可直接使用的标准环境套件、goal-based API 设计（含 reward 重算与 FlattenDictWrapper 兼容封装）、完整超参数和基准曲线，可用于复现实验、检验新算法，以及作为研究选题参考。

**证据与限制：**所有结果均为 MuJoCo 仿真中的实验，未涉及真实机器人迁移；报告为 2018 年发布的技术报告，环境与 OpenAI Baselines 中的实现为当时状态；报告承认 FetchReach 过于简单，部分有缺陷的实现也可能学出成功策略，不应单独据此下结论；HandManipulatePen 任务在报告实验中未被完全解决。

[原文](https://arxiv.org/pdf/1802.09464)
