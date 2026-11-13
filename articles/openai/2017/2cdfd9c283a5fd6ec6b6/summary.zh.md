---
article_id: 2cdfd9c283a5fd6ec6b6
source_content_hash: 837585d71528955a5ebb386f2c74d96c2d055f21658a10beaa4d12f32dc4cde2
generated_at: '2026-11-13T08:37:00+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: b06c17c4dbc6a7
source_anchor: Our system can learn a behavior from a single demonstration delivered
  within a simulator
validation: schema, Chinese text, exact source anchor, source version
---

# 能从一次示范中学习的机器人

文章介绍了完全在仿真中训练、部署到实体机器人的系统，可根据一次 VR 示范在不同初始配置下完成积木堆叠任务。系统由识别物体位置的视觉网络和理解示范的模仿网络组成，前者使用随机化仿真图像，后者通过同任务的成对轨迹训练并利用注意力处理不同长度的示范。作者还发现，向脚本策略输出注入适量噪声、提供出错后的恢复示例，是学得稳健堆叠行为的重要条件。

**阅读价值：**为组合视觉仿真迁移、单次示范条件化控制及恢复行为训练提供具体设计参考，尤其适合分析训练数据如何支持任务泛化。

**证据与限制：**一次示范指测试时的新任务输入，训练阶段仍使用数十种任务及每种任务数千次示范；实体展示主要是积木堆叠，不代表任意操作能力。

[原文](https://openai.com/index/robots-that-learn)
