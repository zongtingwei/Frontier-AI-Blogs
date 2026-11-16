---
article_id: 004ffc8641a5484b2404
source_content_hash: 6b4e7bc64404b2cc9087ce847fccb1be3624867ce198fcb21e97283caa93cf7c
generated_at: '2026-11-16T11:05:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 6b4e7bc64404b2cc9087
source_anchor: require 1000s of times less resources, and look like a promising technique
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  source_content_hash: 6b4e7bc64404b2cc9087ce847fccb1be3624867ce198fcb21e97283caa93cf7c
  reading_scope: full_text
---

# DeepMind NIPS 2016论文简介（三）：稀疏记忆网络、场景理解、探索与价值尺度

这是NIPS 2016会议论文系列简介第三篇，概览四篇论文：用稀疏读写扩展记忆增强神经网络，使稀疏版本求解同类任务时资源需求降低数千倍；Attend, Infer, Repeat框架用循环神经网络对场景中物体逐一推理，可在无监督下计数、定位和分类3D场景物体；用密度模型生成伪计数统一计数式探索与内在动机，在Montezuma's Revenge上从DQN平均不足100分提升到3439分，通过15个房间（DQN仅2个）；Pop-Art方法自适应归一化学习目标，避免奖励裁剪并使57个Atari游戏上的梯度幅度更稳定。

**阅读价值：**为需要了解记忆网络可扩展性、无监督场景解析、稀疏奖励探索和值函数尺度问题的研究者提供方法线索，每篇附arXiv链接和会议展位信息。

**证据与限制：**篇幅为会议简介，各方法细节需查阅原文；Montezuma's Revenge和Atari成绩来自当时报告，适用范围限于相应RL任务。

[原文](https://deepmind.google/blog/deepmind-papers-nips-part-3)
