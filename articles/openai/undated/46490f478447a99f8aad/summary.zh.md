---
article_id: 46490f478447a99f8aad
source_content_hash: c847b1e998bb7440bb7859d50f2333a9d36fe043f76d5cc2e08961f3820f2142
generated_at: '2026-11-13T15:47:46+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: c847b1e998bb7440bb78
source_anchor: We present a method using reinforcement learning to solve the task
  of block stacking shown above.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:46+00:00'
  source_content_hash: c847b1e998bb7440bb7859d50f2333a9d36fe043f76d5cc2e08961f3820f2142
---

# 利用示范缓解强化学习中的稀疏奖励探索难题

报告在 DDPG 与事后经验回放（HER）基础上加入独立示范回放池、行为克隆辅助损失和 Q-filter，仅当价值网络判断示范动作优于当前策略时施加模仿约束，并可在训练时从示范中间状态重置，以帮助策略接触高奖励状态；实验使用 MuJoCo 中的 Fetch 机械臂、物体位置观测及100条人工示范，评估连续控制与多步堆叠任务。相较 HER，推动和滑动任务达到收敛所需步数分别减少至约四分之一和二分之一，方法也完成了该实验设置下 HER 无法完成的抓取放置；完全稀疏奖励下，三块堆叠不使用重置的成功率为99%，四块堆叠使用重置为54%，六块堆叠则在逐块奖励和重置条件下达到32%。消融显示行为克隆损失对长任务尤其关键，Q-filter 在较短任务上改善学习但在长任务中效果不一致，重置也可能损害较简单任务；上述堆叠数字采用各随机种子最佳成功率的中位数，六块任务仅运行一个种子，全部结果来自仿真，不能视为实体机器人可靠完成任务的证明。

**阅读价值：**为稀疏奖励连续控制研究提供可比较的示范融合方案，并通过消融说明持续模仿约束、价值筛选与示范状态重置各自的作用，可用于设计机器人仿真实验及选择基线。

**证据与限制：**困难任务需要大量交互，示范经过人工筛选，六块堆叠示范采集时超过一半被拒收；任意状态重置依赖环境能力。四、五块任务各仅两个随机种子，六块仅一个，且报告展示最佳表现统计，不能据此推断训练稳定性或现实部署成功率。

[原文](https://arxiv.org/pdf/1709.10089)
