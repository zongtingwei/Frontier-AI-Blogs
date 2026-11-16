---
article_id: 34e998ca023fb8c470f5
source_content_hash: e06d28bfc982433ed58a35a40cae764f87b2522411efe9c750c41e628536c5ed
generated_at: '2026-11-16T11:20:45+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: e06d28bfc982433ed58a
source_anchor: DQN achieved human-level performance in almost half of the 50 games
  to which it was applied
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:45+00:00'
  source_content_hash: e06d28bfc982433ed58a35a40cae764f87b2522411efe9c750c41e628536c5ed
  reading_scope: full_text
---

# 深度强化学习：从DQN到AlphaGo

博客概述以原始像素和奖励自主学习的深度强化学习。DQN用Q网络、经验存储与随机回放稳定训练，在50款Atari游戏中近半达到人类水平；后续改进使平均分提高300%，几乎所有游戏达到人类水平。A3C以多线程并行智能体共享模型，减少训练时间和资源，并在多项Labyrinth任务达到人类水平；DPG等方法处理连续控制。AlphaGo结合自我对弈学习的价值网络、策略网络与树搜索，2015年10月首胜职业棋手，2016年3月以4比1战胜李世石。

**阅读价值：**可作为早期深度强化学习方法谱系索引，区分经验回放、异步策略学习、连续控制及自我对弈搜索，并定位Atari、三维导航、机器人和围棋等评测场景。

**证据与限制：**内容为当时官方研究综述，成绩主要来自游戏和模拟控制基准，不能直接推出现实通用能力；300%是Atari平均分变化，Gorila和A3C的资源比较也依赖各自设置。

[原文](https://deepmind.google/blog/deep-reinforcement-learning)
