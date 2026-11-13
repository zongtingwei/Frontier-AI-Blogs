---
article_id: 56803ee8b1e9eae8b6c4
source_content_hash: 071bc86ec9e9e9238cbc9c9df44711d2771eabcce396eb24d5d99fd7bf1f9084
generated_at: '2026-11-13T15:45:02+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 071bc86ec9e9e9238cbc
source_anchor: we can compute a separate baseline for each factor, whose value can
  depend on all
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:45:02+00:00'
  source_content_hash: 071bc86ec9e9e9238cbc9c9df44711d2771eabcce396eb24d5d99fd7bf1f9084
---

# 利用动作相关因子化基线降低策略梯度方差

报告针对策略梯度估计方差较大的问题，利用策略的因子化结构，为每个动作分量构造依赖状态及其他动作分量、但不依赖该分量采样值的基线，证明在条件独立设定下这种减法不引入偏差，并在梯度分量正交假设下推导最优基线及相对状态基线的方差差异。实现上只拟合一个动作价值函数，通过蒙特卡洛边缘化或以该坐标的平均动作替换采样值生成基线；连续控制实验采用可训练参数数量一致的随机傅里叶特征基线与自然策略梯度，在Hopper、HalfCheetah、Ant及30维灵巧手开门任务中报告更好的学习表现，两种边缘化近似表现相近。五个随机种子的合成目标匹配实验中，2000维任务达到指定阈值的平均迭代数由671.5降至595.5，减少11.3%，12维任务则无改善；盲插孔和双智能体通信实验也显示训练时为基线提供额外信息可加快学习，但这些结果来自模拟或合成任务，且结合GAE的实用配置仍涉及偏差与方差的权衡。

**阅读价值：**为高维连续控制和多智能体训练提供可复用的方差降低思路，并说明如何仅在训练基线中使用额外状态信息，而保持执行策略的观测约束；参数数量受控的比较设计也可作为方法评测参考。

**证据与限制：**最优性分析依赖额外的梯度正交假设，无偏基线构造本身不要求这一假设；一般相关动作需要按依赖结构另建基线。约10%的改善指特定合成任务达到阈值所需迭代数，不能等同于运行时间或普遍收益；价值函数近似误差及GAE引入的偏差也影响实际效果。

[原文](https://arxiv.org/pdf/1803.07246)
