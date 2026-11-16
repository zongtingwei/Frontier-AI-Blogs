---
article_id: 8da77d5b30cfe3e15557
source_content_hash: 63063d4807154e18eabc388c4fcbbdcb58b6d9d8c77ffae2753c82417f04d6fb
generated_at: '2026-11-16T11:05:54+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 63063d4807154e18eabc
source_anchor: winning 155 games and losing just six games out of 1,000
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:54+00:00'
  source_content_hash: 63063d4807154e18eabc388c4fcbbdcb58b6d9d8c77ffae2753c82417f04d6fb
  reading_scope: full_text
---

# AlphaZero：从零自学掌握国际象棋、将棋与围棋

博客介绍发表于《Science》的 AlphaZero 完整评估。AlphaZero 是单一系统，从随机落子和基本规则出发，通过自我博弈强化学习掌握国际象棋、将棋和围棋，训练约9小时（国际象棋）、12小时（将棋）和13天（围棋）。测试中 AlphaZero 在1000局中胜155、负6击败2016年TCEC世界冠军 Stockfish（各程序使用各自设计硬件：Stockfish/Elmo 用44 CPU核，AlphaZero 用单机4个一代TPU加44 CPU核，每局3小时加每步15秒）；对将棋 Elmo 胜率91.2%，对 AlphaGo Zero 胜率61%。其搜索每秒仅约6万局面（Stockfish 约6000万）。棋手分析发现它采取牺牲子力换取长期主动的高动态风格，独立发现了开局、王安全等人类常见模式，也发展出反传统的新策略。

**阅读价值：**说明用深度神经网络加 MCTS 替代手工启发式的通用算法如何实现跨多种完美信息游戏的自学能力，其棋谱可用于研究机器棋风与人类棋理差异；官方称其分析已被用于世界冠军赛的解说并收录进《Game Changer》一书。

**证据与限制：**结果基于官方设定的对局条件（特定硬件、时限、对手版本），围棋部分对比的是 AlphaGo Zero 而非人类冠军；对棋风的定性评价出自受邀棋手的分析，属主观解读；泛化到任意完美信息游戏仅是当时的推测。

[原文](https://deepmind.google/blog/alphazero-shedding-new-light-on-chess-shogi-and-go)
