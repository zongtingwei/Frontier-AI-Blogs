---
article_id: 3441d68dc8e880f96032
source_content_hash: 60d6cffbd8910c3f25dad3e163c545122cf9183faa101348eea34338d09efbe7
generated_at: '2026-11-13T14:57:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 60d6cffbd8910c3f25da
source_anchor: we can train an inverse dynamics model accurate enough to label a huge
  unlabeled source of online data
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T14:57:28+00:00'
  source_content_hash: 60d6cffbd8910c3f25dad3e163c545122cf9183faa101348eea34338d09efbe7
---

# Video PreTraining (VPT)：通过观看无标注网络视频学习行动

报告提出 Video PreTraining (VPT) 方法，将互联网规模预训练范式扩展到序列决策领域：先用约1962小时带动作标注的承包商数据训练一个非因果的逆动力学模型（IDM），再用它为约270k小时的Minecraft网络视频中筛选出的约70k小时“干净”视频段生成动作伪标签，进而用行为克隆训练0.5B参数的行为先验模型。IDM在留出验证集上达到90.6%按键准确率和鼠标移动R² 0.97，且数据效率比直接做行为克隆高约两个数量级；训练IDM仅需约100小时标注数据即可接近饱和。VPT基础模型零样本可砍树、合成木板与工作台（承包商60分钟平均合成5.44个工作台，模型为0.19）。经行为克隆微调后可合成木石工具；再经RL微调（带对预训练策略的KL辅助损失以对抗灾难性遗忘），智能体在10分钟episode内以2.5%成功率合成钻石镐、约20%获得钻石、80%以上合成铁镐，达到或超过人类对照水平（人类分别为12%、15%、57%）。报告开源了承包商数据、模型权重与Minecraft环境。

**阅读价值：**提供将无标注视频转化为动作标注数据、训练行为先验并与RL微调结合的完整配方与具体数字，可参考用于机器人、计算机操作等缺乏动作标签的序列决策领域；开源数据与权重可供复现和后续研究。

**证据与限制：**结果仅基于Minecraft单次训练运行（论文自述因算力限制未做多次重复），RL实验使用248M参数较小模型；成功合成钻石镐仅2.5%且在简化动作空间的已有工作中可比性有限；文本条件化仅是初步实验，可控性弱到报告自认尚无实用价值；数据清洗与伪标签质量依赖IDM，模型零样本性能远低于熟练人类玩家。

[原文](https://arxiv.org/pdf/2206.11795)
