# MuZero无需规则学习模型并规划四类游戏

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2020.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2020-12-23

MuZero无需预先获得规则，只用深度网络学习环境中的价值、策略和奖励，再结合前瞻树搜索规划。官方报告其在Atari基准超越此前算法，在围棋、国际象棋和日本将棋达到AlphaZero的超人表现；Reanalyze变体90%的时间复用模型重规划，围棋每步思考从0.1秒增至50秒时棋力提高逾1000 Elo。Ms Pac-Man实验还显示增加规划模拟可加快学习并提升最终表现。

### 用途

为未知动力学环境中的学习型规划提供具体架构，可据价值、策略、奖励三要素及树搜索设计强化学习实验，并评估规划预算与数据复用的作用。

### 证据与限制

结果限于围棋、棋类和Atari等游戏基准及既定训练设置；机器人、工业系统等应用仅为作者展望，博客没有真实环境验证。更高Elo和规划收益也依赖额外计算与模拟次数。

[原文](https://deepmind.google/blog/muzero-mastering-go-chess-shogi-and-atari-without-rules)
