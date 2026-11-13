---
article_id: f8a1d84d12c92bca4a56
source_content_hash: d8006983dfa60400a638cceaa8def6903cca15b6824fa449c57e48c4f0400620
generated_at: '2026-11-13T15:09:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d8006983dfa60400a638
source_anchor: nearby terrain 8x8 grid of height, traversability
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:02+00:00'
  source_content_hash: d8006983dfa60400a638cceaa8def6903cca15b6824fa449c57e48c4f0400620
---

# OpenAI Five 模型架构技术报告

该报告（2018年6月6日）介绍 OpenAI Five 的神经网络架构，即用于 Dota 2 的强化学习智能体。输入为五个玩家视角的结构化观测：每位英雄的单位属性（生命值、攻击、被英雄攻击等）、最近12帧的朝向、绝对位置与技能、物品、修饰符（Buyback 费用、冷却、死亡次数、传送目标等）经嵌入、全连接层（FC-relu）与 max-pool 编码；另包含全队英雄的相对距离信息、附近地形 8x8 网格（高度、可通行性、小兵占用）以及游戏全局状态（glyph 冷却、是否夜晚、小兵波次时间、信使物品等）。各实体编码按敌方/友方英雄、非英雄单位、信使等类别分组，经 FC-relu 和 max-pool 后切片拼接，输入1024单元的 LSTM。输出端通过注意力（点积）计算可用动作嵌入与单元注意力键，再用 Softmax 加 Sample/Argmax 依次选出动作及其参数（Offset X/Y、Move X/Y、传送目标、延迟、目标单位）。

**阅读价值：**可用于了解早期大规模强化学习智能体如何处理高维结构化游戏状态：包括实体嵌入、分组池化、LSTM 时序建模与注意力式动作选择的完整流水线，对设计多智能体或复杂动作空间的策略网络有参考意义。

**证据与限制：**报告仅为架构图示说明，不包含训练超参数、胜率、对局结果或与其他方法的对比数据；页面内容以图示标注为主，部分字段为图中的截断文字。架构描述仅代表当时版本，不代表系统现状。

[原文](https://cdn.openai.com/research-covers/openai-five/network-architecture.pdf)
