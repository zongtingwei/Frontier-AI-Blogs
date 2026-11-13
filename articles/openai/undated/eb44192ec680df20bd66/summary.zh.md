---
article_id: eb44192ec680df20bd66
source_content_hash: eaa6e0f4cd9710a38842a034b56ce5d58a816a3edf8eb19ce99d8d27d97168ad
generated_at: '2026-11-13T15:46:57+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: eaa6e0f4cd9710a38842
source_anchor: This provides an expression for computing the gradient which correctly
  accounts for the dependence
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:57+00:00'
  source_content_hash: eaa6e0f4cd9710a38842a034b56ce5d58a816a3edf8eb19ce99d8d27d97168ad
---

# 通过元强化学习学习探索：采样分布与适应后回报

报告将元强化学习解释为学习如何在新环境中迅速获得有效采样分布，提出 E-MAML，在元梯度中纳入初始轨迹采样对更新后回报的影响；另一方法 E-RL² 在循环网络前向过程中保留探索阶段信息，但计算训练回报时不计探索阶段的即时奖励，使早期行为由后续收益评价。实验使用可改变地块含义和动力学的 Krazy World，以及20×20迷宫，在32个训练环境和64个留出测试环境上评估，并将完整实验重复64次取平均；梯度式方法测试时进行一次策略更新，循环方法则先经历三个探索回合，再评估后续回合。Krazy World 中 E-MAML 比 MAML 收敛更快，但最终表现相近，E-RL² 最终表现最好且初期方差较高；迷宫中循环方法整体更优，地块覆盖、重复遇险和到达目标等启发式指标也支持所提方法改善环境识别，但额外梯度项是否确实对应更强探索仍被报告列为开放问题。

**阅读价值：**为检查元强化学习目标是否遗漏采样依赖提供推导参考，并展示如何结合适应前后回报、状态覆盖和环境识别指标评估快速适应，而不只比较最终奖励。

**证据与限制：**证据限于两类合成环境，不能据此断言可迁移到真实控制任务。不同算法采用不同适应机制和测试回合安排；探索指标是启发式代理，E-RL² 也属于受 E-MAML 启发的扩展，并非同等严格的推导结果。

[原文](https://arxiv.org/pdf/1803.01118)
