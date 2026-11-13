---
article_id: 651269d672dc617c6b43
source_content_hash: 90f9c0a9fdf1f9bfbd454a1aadfd6c13269acb770dd7de04331fb7589f110ca1
generated_at: '2026-11-13T15:44:41+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 90f9c0a9fdf1f9bfbd45
source_anchor: the agent learns the value function with fewer interactions
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:41+00:00'
  source_content_hash: 90f9c0a9fdf1f9bfbd454a1aadfd6c13269acb770dd7de04331fb7589f110ca1
---

# POLO：结合在线规划、离线价值学习与探索的控制框架

报告提出 POLO，在准确内部动力学模型的前提下，将在线模型预测控制、离线价值函数学习和不确定性驱动探索结合：控制器以价值估计作为规划末端回报，从经验回放中的状态通过多步轨迹优化生成学习目标，并利用带随机先验的价值网络集成及乐观聚合，引导时间上连贯的探索。理论分析说明，在相应优化条件下，多步规划能够减弱价值近似误差的影响，多步贝尔曼更新也有助于加快信息传播；实验中，无奖励二维环境的32步规划比逐步随机探索和单步决策覆盖更多区域，人形起身与手内物体重定向任务中，学习末端价值的 POLO优于相同规划时域的纯控制器，较长目标生成时域还减少了所需环境交互。报告的人形任务使用12,000个仿真时间步，相当于96秒环境经历，但计算需要24个CPU核小时；这些结果支持在已知准确模型时提高控制学习效率，不能解释为实体机器人在96秒墙钟时间内完成学习，也未解决动力学模型失准问题。

**阅读价值：**可作为具有可靠仿真模型的连续控制研究基线，用于分别检验末端价值、规划时域、多步学习目标和集成探索的贡献，并帮助区分环境样本效率与实际计算成本。

**证据与限制：**主要证据来自仿真且假设内部动力学准确，不能直接外推到实体机器人或模型未知场景；理论界依赖相应的规划优化条件，一般随机系统还要求优化反馈策略，局部数值求解并不自动保证该界，与无模型方法的资源比较也具有前提差异。

[原文](https://arxiv.org/pdf/1811.01848)
