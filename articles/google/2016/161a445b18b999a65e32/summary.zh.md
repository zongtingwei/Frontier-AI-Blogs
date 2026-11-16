---
article_id: 161a445b18b999a65e32
source_content_hash: d002cfd78e20ce909411d2cfee4504bf795364b98d2cdfdc7e70386c476c6e45
generated_at: '2026-11-16T15:46:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d002cfd78e20ce909411
source_anchor: Our results show it can be trained to accurately simulate the physical
  trajectories of
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:35+00:00'
  source_content_hash: d002cfd78e20ce909411d2cfee4504bf795364b98d2cdfdc7e70386c476c6e45
  reading_scope: full_text
---

# Interaction Networks：用于学习物体、关系与物理推理的报告

报告提出 interaction network（IN），将系统表示为带属性的图，节点为物体、边为关系，用关系模型 φR 预测每条交互的效应，聚合后由对象模型 φO 预测下一步动态，并可附加 φA 推断系统抽象属性（如势能）。模型在三个由物理引擎模拟的二维域上训练与评测：n-body 引力系统（训练 6 体，测试 3/6/12 体）、盒中弹跳球（训练 6 球，测试 3/6/9 球）、弹簧质点串与刚性圆碰撞（训练 15 质点一端固定，测试不同数量与固定方式）。数据来自 2000 个场景各 1000 步，采样 100 万训练对，fR 为 4 层各 150 维的 MLP，fO 为 1 层 100 维 MLP，用 Adam 训练。结果：单步预测的测试 MSE 远低于常速基线、扁平 MLP 基线和去掉交互的 IN 变体（n-body 0.25 对 79/76，Balls 0.0020，String 0.0011），仅训练单步预测即可滚动出数千步、视觉上接近真实的轨迹；对更多或更少物体数的系统可自动泛化，能量估计也明显优于 MLP 基线（n-body MSE 1.4 对 19）。报告称这是第一个通用可学习物理引擎。

**阅读价值：**可作为图神经网络与对象中心物理模拟结合的经典技术参考：了解如何用图结构输入显式建模物体间关系、如何通过函数共享实现变数量物体与关系的组合泛化，以及训练中噪声注入、L2 正则化效应矩阵等提升长步滚动稳定性的具体做法。

**证据与限制：**所有结果基于自定义物理引擎生成的二维模拟数据（含人工设定参数范围），非真实观测或图像输入；n-body 与碰撞系统本身是混沌系统，长步滚动中微小误差会导致与真值偏离，仅是视觉上合理；模型要求关系作为显式输入，未含感知前端，报告也指出大规模系统需剔除可忽略交互等未来工作。

[原文](https://arxiv.org/pdf/1612.00222)
