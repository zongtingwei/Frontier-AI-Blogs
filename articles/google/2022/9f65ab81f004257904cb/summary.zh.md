---
article_id: 9f65ab81f004257904cb
source_content_hash: 473636fe8919d52d0fe89ab2a668a442fc225e49d564dfdfae23c300cc577845
generated_at: '2026-11-16T11:12:05+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 473636fe8919d52d0fe8
source_anchor: To address many of these issues, we created a dataset of purposefully
  designed videos of real-world activities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:05+00:00'
  source_content_hash: 473636fe8919d52d0fe89ab2a668a442fc225e49d564dfdfae23c300cc577845
  reading_scope: full_text
---

# Perception Test：多模态真实视频感知评测

Perception Test用真实活动视频、音频和文本评估通用感知，包含物体与点跟踪、时序动作与声音定位、多选及定位式视频问答六类任务。37种脚本由100余名参与者拍摄，形成11609段平均23秒的视频，并附时空标注；20%数据可选作微调，其余为公开验证集和仅能通过服务器评测的保留测试集，诊断维度覆盖语义、物理、时序记忆和抽象能力。

**阅读价值：**可用统一数据和任务比较多模态模型，按计算任务、场景与推理类型定位记忆、遮挡跟踪或时序理解等薄弱环节。

**证据与限制：**数据以脚本化简单游戏和日常活动为主，不能单独证明开放环境或人类级感知；20%微调设置与外部预训练假设也影响可比性。博客未给出模型排名，参与者与场景多样性目标不等于全面代表性。

[原文](https://deepmind.google/blog/measuring-perception-in-ai-models)
