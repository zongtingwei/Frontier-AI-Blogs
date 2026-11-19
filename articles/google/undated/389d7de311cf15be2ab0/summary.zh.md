---
article_id: 389d7de311cf15be2ab0
source_content_hash: 02eeac0932a197403611cd93f3752214c00f4ad6ce5723dd1a01e524342246d6
generated_at: '2026-11-19T05:32:17+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 02eeac0932a197403611
source_anchor: Joel Z. Leibo1                          Vinicius Zambaldi1                     Marc
  Lanctot
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:32:17+00:00'
  source_content_hash: 02eeac0932a197403611cd93f3752214c00f4ad6ce5723dd1a01e524342246d6
  reading_scope: full_text
---

# DeepMind报告：序贯社会困境（Sequential Social Dilemmas）中的多智能体强化学习

报告提出序贯社会困境（SSD）框架，将社会困境从矩阵博弈的原子化合作/背叛选择扩展为时间延伸的马尔可夫博弈，保留社会困境不等式（R>P、R>S、2R>T+S、以及贪婪T>R或恐惧P>S）作为形式定义。作者用各自独立的深度Q网络（DQN）智能体在两个二维网格博弈中做实证博弈论分析：Gathering（摘苹果，可用光束标记对手）和Wolfpack（两狼围捕猎物，团队奖励rteam高于单独捕获rlone）。通过 empirical payoff matrix 分类发现两博弈在 MGSD 范式下均为囚徒困境结构，但作为 SSD 行为预测相反：Gathering 中背叛（用光束攻击）更难学，资源稀缺（Napple 大）或冲突成本低（Ntagged 小）时侵略性（beam-use rate）上升；Wolfpack 中合作（协同围捕）更难学，捕获半径与团队奖励增大时每捕获平均狼数增加。实验还操纵折扣因子（0.99 vs 0.995）、经验批大小（1e4/1e5/1e6）与网络规模（16 vs 64 隐藏单元），发现网络容量对两博弈背叛倾向的影响方向相反，说明合作与背叛的实现学习难度不同。

**阅读价值：**提供了将社会困境形式化扩展到序贯决策的具体方法（以行为度量阈值划分 ΠC/ΠD、用 empirical game-theoretic analysis 估计 R/P/S/T），可用于多智能体学习中涌现合作的仿真研究设计，并为通过环境参数（资源丰度、冲突成本、群体奖励）和智能体参数（折扣、经验批、网络容量）干预社会均衡提供可复用的实验范式。

**证据与限制：**结论限于两个2D网格仿真游戏和DQN独立学习者的特定设置，属于描述性学习动力学研究，不涉及人类行为数据或现实干预验证；智能体不含对应社会心理学变量的内部结构，报告自述仅覆盖“习惯性”合作部分；电子游戏观测为低维RGB局部视野，外推到更复杂环境未经验证。

[原文](https://storage.googleapis.com/deepmind-media/papers/multi-agent-rl-in-ssd.pdf)
