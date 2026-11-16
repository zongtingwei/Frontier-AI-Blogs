---
article_id: 43467856dbd3a568a5e2
source_content_hash: 2067821dc42bd22b3f2273b71c5160103f76723202ade05a099c73eb23c13b95
generated_at: '2026-11-16T15:45:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2067821dc42bd22b3f22
source_anchor: AlphaZero achieved within 24 hours a superhuman level of play in the
  games of chess and shogi
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:07+00:00'
  source_content_hash: 2067821dc42bd22b3f2273b71c5160103f76723202ade05a099c73eb23c13b95
  reading_scope: full_text
---

# AlphaZero 技术报告：通过自博弈通用强化学习算法掌握国际象棋与将棋

报告介绍 AlphaZero 算法，将 AlphaGo Zero 的自博弈强化学习推广为通用算法，应用于国际象棋、将棋和围棋。除游戏规则外不使用任何领域知识，AlphaZero 用深度神经网络结合通用 MCTS 搜索替代手工评估函数与 alpha-beta 剪枝，从随机初始化开始自我对弈训练。训练各进行 700,000 步（批大小 4,096），使用 5,000 块第一代 TPU 生成自博弈对局、64 块第二代 TPU 训练网络；国际象棋训练约 9 小时、将棋约 12 小时、围棋约 34 小时。在每步 1 分钟的 100 局比赛中，AlphaZero 对 Stockfish 战绩为赢 28、和 72、负 0，对 Elmo 赢 90、负 8，并击败训练 3 天的 AlphaGo Zero。训练中，AlphaZero 约 4 小时（300k 步）超越 Stockfish，不到 2 小时（110k 步）超越 Elmo。搜索速度方面，AlphaZero 在国际象棋中每秒仅评估 8 万个局面，远低于 Stockfish 的 7,000 万个，但 MCTS 随思考时间的扩展性更好。与 AlphaGo Zero 的区别包括：优化期望结果而非二元胜负、不使用对称数据增广、持续更新单一神经网络、超参数在三个游戏中通用。报告还分析其独立发现并常用人类流行开局，并列举了所用领域知识的五条边界（规则编码、输入输出平面结构等）。

**阅读价值：**可用于理解 AlphaZero 相对 AlphaGo Zero 的具体算法改动、输入/动作表示（如 8×8×73 棋步编码）、训练与评测设置，以及基于神经网络的 MCTS 与 alpha-beta 搜索的对比分析；报告附录中的对局和开局统计可作为棋力定性分析的素材。

**证据与限制：**结果基于 2017 年报告中的特定软硬件设置（TPU 数量、对手版本 Stockfish 8 与 Elmo WCSC27、每步 1 分钟且禁用 pondering），不代表当前程序的表现；对局样本量有限（各 100 局），Elo 标度受和棋压缩影响；报告未引入传统引擎的开局库、残局表等增强技术，作者称这些扩展留待后续研究。

[原文](https://arxiv.org/pdf/1712.01815)
