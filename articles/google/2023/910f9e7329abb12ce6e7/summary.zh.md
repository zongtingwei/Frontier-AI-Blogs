---
article_id: 910f9e7329abb12ce6e7
source_content_hash: cd351adbd848bdc7e6b3c727a1fa0f33b589a549567c6afe9893fb7b1a154355
generated_at: '2026-11-16T11:20:33+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: cd351adbd848bdc7e6b3
source_anchor: In testing RT-2 models in more than 6,000 robotic trials, the team
  found that RT-2
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:20:33+00:00'
  source_content_hash: cd351adbd848bdc7e6b3c727a1fa0f33b589a549567c6afe9893fb7b1a154355
  reading_scope: full_text
---

# RT-2将视觉语言知识转化为机器人动作

RT-2是基于Transformer的视觉—语言—动作模型，以网络文本和图像训练，并能直接输出机器人动作，将高层推理与低层操作合入单一模型。博客介绍，少量机器人训练数据即可帮助其把视觉语言知识迁移到未训练任务，例如识别并丢弃垃圾。超过6000次机器人试验中，RT-2在已见任务上与RT-1相当，未见场景表现由RT-1的32%升至62%。

**阅读价值：**展示了利用网络视觉语言预训练减少逐任务机器人训练需求的路径，其已见与未见任务对照也可作为泛化评测设计参考。

**证据与限制：**结果来自研发团队的机器人试验，博客未在此展开任务构成、环境差异及失败案例；62%与32%是该测试设置下的表现，不能直接推断为人居环境中的通用机器人能力。

[原文](https://blog.google/innovation-and-ai/products/google-deepmind-rt2-robotics-vla-model)
