---
article_id: 79b48758ae4bc1586698
source_content_hash: bbf425507b34c816780d96b5501e322e3e0ce068159018d4d27179256ef9ef67
generated_at: '2026-11-13T15:08:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bbf425507b34c816780d
source_anchor: OpenAI Five leveraged existing reinforcement learning techniques, scaled
  to learn from batches of approxi-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:57+00:00'
  source_content_hash: bbf425507b34c816780d96b5501e322e3e0ce068159018d4d27179256ef9ef67
---

# OpenAI Five 技术报告：大规模深度强化学习玩 Dota 2

报告介绍 OpenAI Five，一个用自我博弈强化学习训练的 Dota 2 智能体。模型约为1.59亿参数的单层4096单元LSTM，用PPO算法训练，五个英雄各由同一策略的副本控制。训练系统运行于 Rapid 平台，峰值使用最多1536块优化器GPU，有效批大小最高约294万时间步；2018年6月30日至2019年4月22日的训练共消耗770±50 PFlops/s·days 优化算力。2019年4月13日 OpenAI Five 以2-0击败 Dota 2 世界冠军 OG，并在 OpenAI Five Arena 中对7257场比赛取得99.4%胜率（其中约3140场胜利来自对手弃赛）。报告还提出 surgery 工具，在环境和模型频繁变更下延续训练，10个月内执行二十余次；对照实验 Rerun 仅用2个月和约150 PFlops/s·days 达到并超过原智能体水平（对其胜率超98%）。消融实验表明增大批大小带来次线性加速，数据陈旧（staleness）超过约8个版本或样本复用2-3次都会显著拖慢训练，延长折扣视界（最长6-12分钟）可提升胜率。

**阅读价值：**了解大规模 RL 训练系统的工程细节：分布式 rollout/optimizer 架构、surgery 跨版本续训方法、staleness 与 sample reuse 的量化影响，以及批大小扩展的实证结论，可供设计长周期分布式强化学习实验参考。

**证据与限制：**结果限于 Dota 2 且当时有明确限制：仅支持117个英雄中的17个、不含幻象类道具、部分动作（购买物品、买活、信使等）由脚本控制而非策略。Arena 胜率统计将弃赛计为胜利，可能高估；算力数字为估计值且有5-10%误差；batch size 消融仅覆盖训练早期（TrueSkill 175 以下），对后期是否线性加速无结论。对人胜绩为当时赛事结果，不代表现今系统能力。

[原文](https://cdn.openai.com/dota-2.pdf)
