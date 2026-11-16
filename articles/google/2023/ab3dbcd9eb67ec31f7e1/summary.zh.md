---
article_id: ab3dbcd9eb67ec31f7e1
source_content_hash: ed2b19205ff7bbccce19e817366185c99f2a3dad53200e4c68e4ccc28c2ea719
generated_at: '2026-11-16T15:43:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ed2b19205ff7bbccce19
source_anchor: we propose a policy conditioning method using such rough trajectory
  sketches, which we call RT-
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:41+00:00'
  source_content_hash: ed2b19205ff7bbccce19e817366185c99f2a3dad53200e4c68e4ccc28c2ea719
  reading_scope: full_text
---

# RT-Trajectory：用粗略轨迹草图条件化机器人策略以实现新任务泛化

报告提出 RT-Trajectory，一种用 2D 粗略轨迹草图作为策略条件输入的方法：训练时从演示数据中自动提取后验（hindsight）轨迹标签，将末端执行器位置投影到相机视图，配合时间颜色编码、高度编码（2.5D）和夹爪抓放交互标记，并以类似 RT-1 的 Transformer 策略通过行为克隆训练。推理时轨迹草图可由人工绘制、人类第一视角演示视频、LLM 代码生成（Code as Policies）或图像生成模型产生。在 Everyday Robots 移动操作平台上，用 RT-1 演示数据（约 73K 真机演示、542 个已见任务）训练，在 7 个未见技能、共 64 次试验评估中，RT-Trajectory (2.5D) 总成功率为 67%，(2D) 为 50%，显著高于语言条件的 RT-1（16.7%）、RT-2（11.1%）和目标图像条件的 RT-1-Goal（26%）。报告还用离散 Fréchet 距离分析评测轨迹与训练轨迹的相似度，发现新任务需要混合已有动作插值与全新动作泛化。

**阅读价值：**可用于理解机器人策略条件化表示的设计权衡：轨迹草图在表达力与易用性之间取中，既可自动从既有演示数据提取标签，也支持多种推理时轨迹来源。对研究新型任务泛化、视觉提示工程（通过改画轨迹改变策略行为而非重训）以及对比语言/目标图像条件化的实验设计有直接参考价值。

**证据与限制：**实验假设机器人底座与相机静止，仅用末端执行器操作，未涉及全身移动操作；策略尽力跟随轨迹但无法对轨迹施加严格空间约束（如避开易碎物）。评测结果基于单一机器人平台和有限试验次数（每技能场景数从 4 到 12 不等，共 64 次），人工绘制草图还通过“提示工程”筛选，均属研究性评估，不代表通用部署性能。

[原文](https://arxiv.org/pdf/2311.01977)
