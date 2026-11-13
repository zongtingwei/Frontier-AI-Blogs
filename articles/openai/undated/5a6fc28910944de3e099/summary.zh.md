---
article_id: 5a6fc28910944de3e099
source_content_hash: 1b8e15aa5236dc1e6a17a3f522e7fd0c002738497fa4f0c1b395848a2c761895
generated_at: '2026-11-13T15:47:35+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 1b8e15aa5236dc1e6a17
source_anchor: the loss encourages the positive embedding to be closer
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:47:35+00:00'
  source_content_hash: 1b8e15aa5236dc1e6a17a3f522e7fd0c002738497fa4f0c1b395848a2c761895
---

# 多智能体系统中的策略表征学习与泛化评估

报告提出从少量交互回合学习黑箱智能体策略表征的编码器—解码器框架：多层感知机将各观察—动作对编码后取平均，形成回合嵌入，再以该嵌入为条件，通过行为克隆预测同一智能体另一回合的动作，并结合三元组损失拉近同一智能体、分离不同智能体的表征。报告利用智能体交互图区分已有智能体之间新交互的弱泛化与未见智能体的强泛化，在竞争环境 RoboSumo 和合作通信环境 ParticleWorld 中评估聚类、胜负预测与强化学习：RoboSumo 混合目标的弱、强泛化类内／类间距离比分别为0.22和0.21，弱泛化预测准确率为0.73，但强泛化预测以纯模仿目标的0.60最高。策略优化中，对手嵌入改善了留出对手上的表现，混合目标整体最佳；ParticleWorld 的混合嵌入将测试平均奖励从基线的−18.99提高至−17.20，但各方法均无法在同时面对全部28名听者时学得有效说话者，因此该实验缩减至预训练表现最好的14名听者，结果仅支持所测模拟环境与筛选设置下的泛化收益。

**阅读价值：**可作为多智能体行为建模的研究参考：复用交互轨迹构建策略嵌入，用于行为聚类、交互结果预测及条件策略训练；交互图划分方法有助于分别检验新交互与新智能体上的泛化，避免混淆两类能力。

**证据与限制：**证据来自两个模拟环境，RoboSumo 仅使用四足机器人，未验证真实场景、每次超过两个智能体参与的交互或依赖历史的策略。不同目标的优势随任务变化，混合目标并非所有指标最优；策略训练需要取得其他智能体的交互数据，且 RoboSumo 离线嵌入优于在线嵌入，表明交互分布变化仍可能影响效果。

[原文](https://arxiv.org/pdf/1806.06464)
