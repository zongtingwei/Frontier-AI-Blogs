---
article_id: f201fd36f89d3f6b7e1e
source_content_hash: c0d7d7b6073a180837efc6fda33e98081c8097de4ffe0e95531a6a3f57cff144
generated_at: '2026-12-13T13:05:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c0d7d7b6073a180837ef
source_anchor: meta-learning enables significantly more efficient adaptation than
  reactive baselines in the few-shot regime
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T13:05:23+00:00'
  source_content_hash: c0d7d7b6073a180837efc6fda33e98081c8097de4ffe0e95531a6a3f57cff144
  reading_scope: full_text
---

# ICLR 2018报告：基于元学习的非平稳与竞争环境持续适应（RoboSumo）

该报告将非平稳环境下的持续适应问题纳入learning-to-learn框架，基于MAML发展出面向强化学习的梯度元学习方法：把非平稳环境视为马尔可夫链上依次相关的任务序列，元学习初始策略参数θ与自适应步长α，使策略能根据前一任务的经验预测并适应环境变化；执行时用重要性权重校正复用旧经验计算元更新。报告基于MuJoCo设计了两类评测：六足机器人的非平稳运动任务（训练12种双腿失效配置、测试3种held-out配置）和 competitive 多智能体环境RoboSumo及迭代适应游戏（Ant、Bug、Spider三种体型，每局100轮，每轮3个500步的episode）。结果显示少样本情形下元学习适应明显优于无适应、RL2隐式适应和PPO-tracking基线：运动任务中元更新策略在第6-7个episode奖励最高；RoboSumo中面对持续自博弈进步的对手，约100个episode内胜率逐步提升，而基线常下降。在105个agent的TrueSkill排名和1050个agent的10代演化实验中，元学习agent最终胜出。但样本充足时（每轮超过50个episode），tracking反而可学会竞争未见对手，而固定3步元更新的优势不再扩大，说明元学习存在训练期引入的归纳偏置。

**阅读价值：**可作为研究非平稳RL与少样本适应方法的参考：报告给出从概率视角推导MAML到RL setting的完整过程、元策略梯度定理、训练与执行两套算法伪代码，以及RoboSumo环境的观测/动作维度、奖励塑形与校准细节，可用于复现或设计类似的持续适应评测。

**证据与限制：**结论限于MuJoCo仿真中的六足运动与RoboSumo对抗任务，均为模拟实验；元更新固定为3步梯度，对每轮超过50个episode的数据充足场景优势消失；训练需二阶导数，比基线慢约一个数量级；依赖稠密奖励信号，作者明确指出难以用于稀疏奖励；且对较大的分布偏移敏感（对手每迭代更新超过4步时训练可能发散）。

[原文](https://arxiv.org/pdf/1710.03641)
