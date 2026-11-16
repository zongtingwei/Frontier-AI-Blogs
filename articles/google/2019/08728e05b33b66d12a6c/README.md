# 夺旗游戏：复杂协作智能体的涌现

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-05-30

博客报告发表于《Science》的多智能体强化学习研究：训练出的 For The Win（FTW）智能体在 Quake III Arena 夺旗（CTF）中达到人类水平。方法上采用智能体种群训练、每个智能体学习自己的内部奖励（两层优化），并以快慢两个时间尺度运行；智能体仅从像素观测和单场比赛胜负信号学习，且地图布局逐场变化。在40名人类参加的锦标赛中，FTW 超过人类胜率并被认为更具协作性；即使加入267毫秒的观测延迟（接近人类反应时间），强人类玩家也仅赢21%的场次。无监督分析发现智能体自发涌现出跟随队友、在对方基地蹲守等类人行为，且存在直接编码特定游戏状态的神经元。博客还报告该方法已扩展到完整版 Quake III Arena，并成为后来 AlphaStar 的基础之一。

### 用途

展示了种群式多智能体强化学习、内部奖励学习与双时间尺度架构的具体设计与效果，可用于研究复杂多智能体环境下的协作与竞争学习，也为理解智能体涌现行为提供分析思路（如神经网络激活聚类）。

### 证据与限制

结果限于 Quake III Arena CTF 及其变体和该团队自报的扩展实验；人类胜率数据来自40人锦标赛的特定设置；完整版 Quake III 的扩展为博客当时报道的初步结果，未含详细评测。

[原文](https://deepmind.google/blog/capture-the-flag-the-emergence-of-complex-cooperative-agents)
