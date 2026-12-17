---
article_id: c28a78f44544d261da4c
source_content_hash: b790a50cb842e69cd401e7f1f4d69acf8250b1117a8279f3fb9cd9c412d8b38f
generated_at: '2026-12-17T05:37:26+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b790a50cb842e69cd401
source_anchor: The raw task execution videos, collected from the environments described
  above, serve as the sole source
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:25+00:00'
  source_content_hash: b790a50cb842e69cd401e7f1f4d69acf8250b1117a8279f3fb9cd9c412d8b38f
  reading_scope: full_text
---

# VideoWorld：仅从视频学习推理与规划的实验模型

VideoWorld 由豆包团队、北京交通大学和中国科学技术大学联合提出，以原始任务视频为唯一知识来源，用 VQ-VAE 和自回归 Transformer 学习下一帧预测，再由潜在动态模型将跨帧变化压缩为紧凑编码。博客报告，300M 参数模型不依赖强化学习搜索或奖励机制即达到 9×9 围棋职业五段水平，并在多项模拟机器人任务中表现出跨环境泛化；代码和模型当时已开源。

**阅读价值：**可作为无动作标注视频学习、紧凑动态表示和长时程规划的研究案例，并借助其围棋与 CALVIN 潜码可视化及干预实验分析模型所学的时间依赖。

**证据与限制：**主要证据来自围棋和模拟机器人操作，真实视频生成质量及多环境泛化仍是公开挑战；潜码聚类与干预结果支持团队的因果解释，但不等于已证明模型普遍理解现实世界因果。

[原文](https://seed.bytedance.com/en/blog/seed-research-latest-breakthrough-in-video-generation-learning-to-understand-the-world-through-vision-alone-now-open-source)
