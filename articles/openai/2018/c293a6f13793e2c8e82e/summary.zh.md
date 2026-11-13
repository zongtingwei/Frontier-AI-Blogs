---
article_id: c293a6f13793e2c8e82e
source_content_hash: 2fc5fe1e9c98be481e7e5dda957cafa06162f902eb6823b755d9389519754499
generated_at: '2026-11-13T15:44:00+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 2fc5fe1e9c98be481e7e
source_anchor: LOLA agent directly shapes the policy updates of all opponents
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:00+00:00'
  source_content_hash: 2fc5fe1e9c98be481e7e5dda957cafa06162f902eb6823b755d9389519754499
---

# LOLA：通过感知对手学习过程促进多智能体合作

报告提出 LOLA，在优化自身回报时前瞻对手的一步学习，并对对手参数更新求导，以二阶修正项主动影响其学习方向；方法先使用精确价值函数推导，再通过似然比策略梯度估计推广到深度强化学习，并以行为克隆式对手建模替代直接读取对手参数。报告在迭代囚徒困境、迭代匹配硬币和 Coin Game 中评估该方法：50次训练的精确梯度实验中，LOLA 在囚徒困境的平均归一化折扣回报为−1.06，独立学习为−1.98，在匹配硬币中更稳定地接近双方各以50%概率选择正反面的纳什策略，且在所比较算法的囚徒困境循环赛中取得最高平均回报。采用深度循环策略的 Coin Game 实验中，LOLA 拾取自身颜色硬币的比例约为80%，改用对手建模后约为60%，显示合作仍可出现但表现下降；所测更高阶更新未能进一步获益，不过报告没有证明 LOLA 在一般学习规则或全局搜索攻击下不可被利用。

**阅读价值：**为研究多智能体非平稳性和互惠行为提供可比较的方法：区分预测对手动作、预测对手更新与主动影响对手学习，并用精确梯度、采样梯度及对手建模三种条件分析合作收益与信息需求。

**证据与限制：**证据来自三个双智能体模拟任务，不能直接推广到现实交互或任意规模群体；基础更新依赖对手参数及一步学习假设，推导还省略了一个梯度依赖项。对手建模会增加梯度偏差与方差，高阶方法无法获益仅是特定实验结果，不构成普遍稳定性或抗利用保证。

[原文](https://arxiv.org/pdf/1709.04326)
