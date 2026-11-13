---
article_id: 708608a107423a31260a
source_content_hash: df95c31fc8afcd1f3ded4c1ce4ff64b2d45823e23c52b3df53520a0b8a2e5793
generated_at: '2026-11-13T15:46:02+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: df95c31fc8afcd1f3ded
source_anchor: Our approach discretizes the state space with a hash function
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:02+00:00'
  source_content_hash: df95c31fc8afcd1f3ded4c1ce4ff64b2d45823e23c52b3df53520a0b8a2e5793
---

# 利用哈希计数改善深度强化学习的探索

报告将经典访问计数探索扩展到连续及高维状态空间：用哈希函数把相似状态归入同一编码，按访问次数平方根的倒数添加奖励，训练使用环境奖励与探索奖励之和，评估仅计算环境奖励；方法包括随机投影的SimHash、人工设计的BASS图像特征，以及带噪声和二值化约束的自编码器，后者学习编码后再降维计数。所有主实验使用TRPO，在四个稀疏奖励连续控制任务中，SimHash均获得非零回报，而采用高斯动作噪声的基线全部失败；其表现与VIME相比，在MountainCar接近、SwimmerGather更好、HalfCheetah较差，六个Atari游戏训练五千万时间步后，自编码器方案在Frostbite得分5214、基线为2869，但Montezuma’s Revenge中BASS方案仅为238，低于对照伪计数方法的3439。补充实验表明，哈希粒度、奖励系数和任务相关特征都会影响结果，过细编码可能把无关变化当成新状态，过强探索奖励可能压过任务奖励，因此报告提供的是当时部分基准上有效的探索基线，并未建立高维场景下的普遍最优保证。

**阅读价值：**可作为稀疏奖励强化学习的探索基线，用于比较原始观测、人工特征与学习表征如何影响状态计数；粒度和奖励系数实验也为分析无关新颖性导致的探索偏离提供参考。

**证据与限制：**主实验限于四个连续控制任务和六个Atari游戏，图像实验多数使用5个随机种子，自编码器方案使用3个。跨算法比较同时受到策略优化方式和经验复用差异影响；自编码器持续更新还可能改变编码，经典表格计数方法的理论保证不能直接套用。

[原文](https://arxiv.org/pdf/1611.04717)
