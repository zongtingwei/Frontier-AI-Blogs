---
article_id: 859febdd36b4ab8dbe08
source_content_hash: 73d8b4201c9a87edebcff144dea1905e99ca7fa649b582ea3282d3fe60cea383
generated_at: '2026-12-18T02:47:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 73d8b4201c9a87edebcf
source_anchor: centralized learning and decentralized execution in multiagent environments,
  allowing agents to learn to collaborate and compete
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:45+00:00'
  source_content_hash: 73d8b4201c9a87edebcff144dea1905e99ca7fa649b582ea3282d3fe60cea383
  reading_scope: full_text
---

# MADDPG多智能体强化学习算法：合作、竞争与通信

博客介绍OpenAI提出的多智能体强化学习算法MADDPG，采用集中式学习与去中心化执行的actor-critic结构：训练时critic可访问所有智能体的观测和动作，测试时各智能体仅凭自身观测及对他人行为的预测行动。该方法在合作、对抗和通信等多种任务上表现优于DDPG，例如四个红方智能体学会协作追逐两个绿方智能体，绿方则学会分散躲避。

**阅读价值：**可了解多智能体环境中传统去中心化RL（如DDPG、深度Q学习）难以学习的原因，以及集中式critic如何将不可预测环境转为可预测环境；还展示了通信中listener因speaker信息不一致而屏蔽消息的失败案例及其解决思路，适合研究多智能体协作与竞争策略设计时参考。

**证据与限制：**文中结果来自OpenAI在自设模拟任务上的初步研究，未涉及真实环境验证；博客称该方向仍需大量研究才能熟练掌握，对奖励结构冲突等对抗场景的支持基于算法设计描述而非全面评测。

[原文](https://openai.com/index/learning-to-cooperate-compete-and-communicate)
