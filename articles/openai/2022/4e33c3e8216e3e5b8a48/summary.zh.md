---
article_id: 4e33c3e8216e3e5b8a48
source_content_hash: 78c5c6d6b01ef7aaec6642c4f069bcedd6812bf4d5403b1d99c465812e0d8426
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: We can then use the trained IDM to label a much larger dataset of online
  videos
validation: schema, Chinese text, exact source anchor, source version
---

# 通过视频预训练学习玩 Minecraft

研究提出 Video PreTraining：先用少量同步记录视频与操作的数据训练逆动力学模型，再给大量网络视频补充动作标签，以行为克隆学习键鼠操作。基于7万小时标注视频的 Minecraft 模型学会采木、制作工作台等行为；进一步采用分阶段物品奖励进行强化学习微调后，在10分钟回合中有2.5%成功制作钻石镐，展示视频行为先验对长序列任务的帮助。

**阅读价值：**为利用无动作标签视频训练智能体提供可复用的方法思路，并支持比较行为预训练与从随机初始化开始强化学习的差异。

**证据与限制：**实验仅在 Minecraft 中开展，通用计算机操作能力仍是研究展望；钻石镐结果依赖微调和分阶段奖励，成功率不代表稳定掌握任务。

[原文](https://openai.com/index/vpt)
