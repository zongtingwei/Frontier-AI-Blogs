---
article_id: ac681cd0663a3bbe19ff
source_content_hash: fabfb3310f37726d097eb84a9627506bba83cc39bb98a5cddd0e1c1c87976021
generated_at: '2026-11-13T15:44:00+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: fabfb3310f37726d097e
source_anchor: the extrinsic reward is only used for evaluation, not for training.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:44:00+00:00'
  source_content_hash: fabfb3310f37726d097eb84a9627506bba83cc39bb98a5cddd0e1c1c87976021
---

# 好奇心驱动学习的大规模评估：特征选择、迁移与随机性限制

报告在54个模拟环境中研究基于动力学预测误差的好奇心学习，覆盖48款 Atari 游戏、Super Mario Bros.、机器人模拟、双人 Pong 和三维迷宫；核心纯探索实验使用下一状态特征预测的均方误差作为内在奖励，以 PPO 优化策略，移除回合结束信号，并比较原始像素、固定随机特征、变分自编码器和逆动力学特征。正文报告逆动力学与随机特征智能体分别在75%和70%的 Atari 游戏中获得高于随机策略的游戏分数，但外部奖励仅用于这些实验的评估；扩大 Mario 并行环境数量至2048后，智能体探索到11个不同关卡，跨关卡微调则显示逆动力学特征在所测配色变化条件下比随机特征更易迁移。另行结合稀疏外部奖励的迷宫实验中，好奇心辅助智能体通常能学会到达目标，而仅用外部奖励的对照在所有试验中均未找到目标；加入随机变化的电视后学习明显减慢，说明预测误差可能奖励无法消除的随机性，且大批量训练结果不代表样本效率提高。

**阅读价值：**可作为无外部奖励探索实验的设计参考：用固定随机特征建立基线，比较学习特征的迁移收益，并通过移除终止信号、分离训练奖励与评估分数、加入随机干扰来检验收益来源。

**证据与限制：**结果限于模拟环境，游戏分数只是探索质量的代理，部分游戏表现低于随机策略；多数曲线仅汇总三个随机种子，迁移证据来自少量 Mario 条件。稀疏奖励补充实验未经组合权重调优，正文称五款游戏中四款改善，但附表均值仅三款提高；Mario 迁移关卡编号在正文与图中也不一致，因此不宜据此作精确复现或普遍泛化判断。

[原文](https://arxiv.org/pdf/1808.04355)
