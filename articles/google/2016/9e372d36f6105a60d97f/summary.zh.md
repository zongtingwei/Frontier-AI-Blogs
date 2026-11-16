---
article_id: 9e372d36f6105a60d97f
source_content_hash: 3b1c64871fe89bcdf5cb22cbde40a539a054cd7f2a8519bd9b257a2eae81655d
generated_at: '2026-11-16T11:05:46+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 3b1c64871fe89bcdf5cb
source_anchor: UNREAL is able to learn over 10x faster than our previous best A3C
  agent
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:46+00:00'
  source_content_hash: 3b1c64871fe89bcdf5cb22cbde40a539a054cd7f2a8519bd9b257a2eae81655d
  reading_scope: full_text
---

# UNREAL智能体：用无监督辅助任务加速强化学习

博客介绍UNREAL（UNsupervised REinforcement and Auxiliary Learning）智能体，在A3C基础上增加两个辅助任务：像素控制，学习动作如何改变屏幕画面，从而学到对游戏有用的视觉特征；奖励预测，从短历史情境预测即时奖励出现，并按等比例呈现有奖励与无奖励历史以应对稀疏奖励。在13个Labyrinth关卡上，UNREAL学习速度比此前最优A3C快10倍以上，达到专家人类表现的87%，部分关卡超过人类；在57个Atari游戏上平均达到人类表现的9倍。

**阅读价值：**为强化学习研究者提供通过辅助任务提升学习速度和最终性能的具体方法，论文附arXiv链接，可参考其像素控制与奖励预测的设计用于智能体训练。

**证据与限制：**结果来自DeepMind自报的Atari和Labyrinth评测，限于游戏与3D仿真环境；博客未报告在其他领域的效果。

[原文](https://deepmind.google/blog/reinforcement-learning-with-unsupervised-auxiliary-tasks)
