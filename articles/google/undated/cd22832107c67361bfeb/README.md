# AlphaZero 技术报告：单一算法通过自我对弈掌握国际象棋、将棋与围棋

[Google 报告目录](../../../../indexes/zh/google/reports.md) · [原始 PDF](files/9e298fbfbcfbb50c46379707cc77a9eaec303e9d310dbbb85a31d04896da4b5f.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：未标注

报告介绍 AlphaZero，一个泛化的自我对弈强化学习算法，是 AlphaGo Zero 的通用版本：用深度神经网络输入棋盘局面、输出走子概率与胜负预期，配合通用蒙特卡洛树搜索（MCTS），除游戏规则外不使用任何领域知识、开局库或残局库。与 AlphaGo Zero 相比，算法改为估计期望结果（以适应国际象棋和将棋的和棋）、不假设棋盘对称性、维持单一持续更新的网络。三种棋共用相同网络架构（19个残差块、256个卷积核）与超参数，唯一例外是探索噪声和学习率调度。训练各进行700,000步：国际象棋约9小时、将棋约12小时、围棋约13天，训练期间使用5,000块第一代TPU生成自我对弈、16块第二代TPU训练网络。评估中，AlphaZero 在1000盘国际象棋对局中以155胜6负击败2016年TCEC冠军 Stockfish 8，将棋总胜率91.2%（执黑98.2%）击败2017年CSA冠军 Elmo，围棋以61%胜率击败 AlphaGo Zero。AlphaZero 每秒仅搜索约6万局面（Stockfish 约6千万、Elmo 约2千5百万）；思考时间压缩至对手1/10时仍战胜 Stockfish，而以对手1/100时间对 Elmo 胜率为46%，并非整场获胜。

### 用途

可用于了解 AlphaZero 与 AlphaGo Zero 的具体算法差异（期望结果估计、去除对称性假设、单一网络持续更新）、训练配置与对局评估条件；补充材料提供算法伪代码、输入/动作表示细节及约310盘完整对局棋谱，适合研究自我对弈强化学习与 MCTS 结合的复现与教学参考。

### 证据与限制

结果仅限国际象棋、将棋、围棋三类完全信息、规则已知的双人棋类，不能直接推广到其他领域；对比实验中对手程序按其设计硬件（44个CPU核心）运行，AlphaZero 使用TPU，硬件不直接可比；对局与 Elo 评测结果由报告作者报告，Stockfish、Elmo 版本与时间控制等条件以当时设置为准；对训练耗时与性能的描述反映当时硬件条件，不代表当前可复现成本。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphazero-shedding-new-light-on-chess-shogi-and-go/alphazero_preprint.pdf)
