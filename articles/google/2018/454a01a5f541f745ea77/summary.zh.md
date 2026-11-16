---
article_id: 454a01a5f541f745ea77
source_content_hash: 5d8006aa18187b771b6433d533be9dfa09a10223580fed7b11fc416d6b917b1e
generated_at: '2026-11-16T11:12:33+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 5d8006aa18187b771b64
source_anchor: Crucially, they learn to do this by themselves and without the need
  for human-labelled datasets
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:33+00:00'
  source_content_hash: 5d8006aa18187b771b6433d533be9dfa09a10223580fed7b11fc416d6b917b1e
  reading_scope: full_text
---

# 学习编写生成图像的绘图程序

研究让深度强化学习智能体操作绘图程序，控制笔触及画笔大小、压力和颜色，并通过判别器区分其画作与真实图像的程度获得对抗奖励，无需人工标注或人类示范。智能体据此学习生成MNIST数字、复现指定图像，并在名人面部数据上画出形状、色调和发型等主要特征。输出是控制模拟画笔的动作序列，因此比直接输出像素更可解释，也展示了向其他相似绘图环境迁移的可能。

**阅读价值：**为视觉程序合成、可解释生成模型和基于工具的智能体提供了训练框架，可借鉴其环境接口与学习型奖励设计。

**证据与限制：**结果主要是数字、字符和有限笔触肖像等演示，未给出统一量化画质指标；作者明确称这只是灵活程序合成的一小步，不能据此推断已具备类人泛化或沟通能力。

[原文](https://deepmind.google/blog/learning-to-write-programs-that-generate-images)
