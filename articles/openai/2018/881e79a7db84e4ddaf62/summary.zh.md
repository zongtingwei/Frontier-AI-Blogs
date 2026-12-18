---
article_id: 881e79a7db84e4ddaf62
source_content_hash: 6868d9708b1b27c018b2d03ca7aedfd3b1b81f558eece612a38a132ac873ded0
generated_at: '2026-12-18T02:47:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6868d9708b1b27c018b2
source_anchor: Our team of five neural networks, OpenAI Five, has started to defeat
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:54+00:00'
  source_content_hash: 6868d9708b1b27c018b2d03ca7aedfd3b1b81f558eece612a38a132ac873ded0
  reading_scope: full_text
---

# OpenAI Five：五个神经网络在 Dota 2 中战胜业余人类队伍

博客介绍 OpenAI Five（五个神经网络组成的队伍）已开始在有条件限制下击败 Dota 2 业余人类队伍，目标是当年 8 月在受限英雄池下挑战顶级职业选手。系统每天自博弈相当于 180 年的游戏量，使用放大的 Proximal Policy Optimization 在 256 GPU 和 128,000 CPU 核心上训练，每个英雄用独立 LSTM，不使用人类数据或搜索。博客称这表明强化学习在大规模算力下可实现长时程规划，无需根本性新算法，但当前版本存在禁用隐身、仅 5 个无敌信使等限制，且 last-hitting 水平仅约为 Dota 玩家中位数。

**阅读价值：**可了解 Dota 2 作为 AI 基准的四个难点（长时程、部分可观测、高维动作与观察空间）及对应的技术方案，包括 γ 衰减到半衰期五分钟、随机化训练、20% 对抗历史版本防止策略坍缩、team spirit 超参数协调五个网络，以及 Rapid 通用 RL 训练系统的 rollout/optimizer 架构，对研究大规模自博弈训练有参考价值。

**证据与限制：**战绩仅限于受限制规则下的业余、半职业队伍及公司内部队伍，未击败顶级职业选手；AI 直接读取结构化游戏状态而非像素，操作速度与反应时间（约80ms）优于人类，与人类条件不完全对等；目标和升级路线（如备战 The International）仅为当时计划，博客未报告最终结果。

[原文](https://openai.com/index/openai-five)
