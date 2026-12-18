---
article_id: e603f49506154d376a1d
source_content_hash: e276aacf382dab35c887750fae325fa0203d2f94dbbdd02fbf36b3789fe68bd3
generated_at: '2026-12-18T02:47:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e276aacf382dab35c887
source_anchor: can generate 4-minute musical compositions with 10 different instruments
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:21+00:00'
  source_content_hash: e276aacf382dab35c887750fae325fa0203d2f94dbbdd02fbf36b3789fe68bd3
  reading_scope: full_text
---

# MuseNet：可生成多风格多乐器乐曲的深度神经网络

博客介绍 MuseNet，一个基于 GPT-2 同类无监督技术的 Sparse Transformer 模型（72 层、24 个注意力头、4096 token 上下文），通过预测数十万 MIDI 文件中的下一 token 学习和声、节奏与风格，可生成最长 4 分钟、10 种乐器的乐曲，并融合从乡村到莫扎特、披头士等风格。训练数据来自 ClassicalArchives、BitMidi 捐赠的 MIDI 集合及 MAESTRO 数据集，训练中采用了转调、音量增强、mixup 等数据增强，并加入内部分类器（inner critic）筛选生成样本。博客当时提供 simple 模式播放预生成样本、advanced 模式直接与模型交互生成新曲。

**阅读价值：**了解基于 Sparse Transformer 的长上下文音乐生成方法，包括作曲家与乐器 token 条件生成、MIDI 编码方案（chordwise、byte pair encoding）、多种 embedding 设计与数据增强技巧，可用于研究音乐生成或评测长程结构能力。

**证据与限制：**博客发布于 2019 年，其介绍的模型与在线演示为当时状态，不代表今天仍可访问或可用。指定的乐器只是倾向性建议而非硬性约束；风格与乐器的不常见搭配（如肖邦配贝斯与鼓）生成效果较差。博客未提供用户可复现的评测数据。

[原文](https://openai.com/index/musenet)
