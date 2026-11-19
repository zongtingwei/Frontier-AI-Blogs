---
article_id: cf6430fa5902984d6b35
source_content_hash: 1e16e0cedb7373c3b72d84be5c2ce54852854673247d97a86802dd1c63567cd5
generated_at: '2026-11-19T05:31:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1e16e0cedb7373c3b72d
source_anchor: Human-level control through deep reinforcement
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:57+00:00'
  source_content_hash: 1e16e0cedb7373c3b72d84be5c2ce54852854673247d97a86802dd1c63567cd5
  reading_scope: full_text
---

# DQN 深度强化学习实现人类水平 Atari 游戏控制（Nature 论文）

报告提出深度 Q 网络（DQN），用深度卷积神经网络直接从原始像素和游戏分数学习动作价值函数，端到端玩 Atari 2600 游戏。为解决非线性函数逼近下 Q-learning 不稳定的问题，报告引入两项关键机制：experience replay 随机采样历史经验以打破观测序列相关性，以及每 C 步更新的独立目标网络以降低目标与 Q 值之间的相关性。网络输入为预处理后的 84×84×4 图像，含三个卷积层和一个 512 单元全连接层，训练共 5000 万帧（约 38 天游戏时间），各游戏使用同一算法、网络结构和超参数。在 49 个游戏上，DQN 在 43 个游戏中超过此前最佳强化学习方法，超过半数（29 个）游戏达到专业人类测试员 75% 以上的水平；消融实验证明 replay memory、独立目标 Q 网络与卷积架构各自对性能有贡献，t-SNE 可视化显示学到状态表征可泛化至人类玩家数据。

**阅读价值：**了解深度强化学习的奠基性方法：experience replay 与目标网络两项稳定化技术的原理与消融证据，可作为研究和复现 DQN 类算法的核心参考文献，其网络架构与训练细节（超参数表、评估流程）在 Methods 中完整给出。

**证据与限制：**评测限于 Atari 2600 平台共 49 个游戏，人类对比基于约 2 小时练习、每局最长 5 分钟、30 次评估回合的平均分数，音频对人类和智能体均关闭；训练时奖励被裁剪到 [-1,1]，可能损失对不同量级奖励的区分。对需要长时程规划的游戏（如 Montezuma's Revenge）表现仍差。超参数由 5 个验证游戏的非正式搜索得出，未做系统网格搜索；报告未涉及 Atari 之外的领域验证。

[原文](https://deepmind-media.storage.googleapis.com/dqn/DQNNaturePaper.pdf)
