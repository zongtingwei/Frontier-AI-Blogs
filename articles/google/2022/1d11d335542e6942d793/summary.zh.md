---
article_id: 1d11d335542e6942d793
source_content_hash: ed6eef35d42497a47159af3dd7cb0afba8daef679ce0b4067c9e6fca4e9e8460
generated_at: '2026-11-16T15:44:29+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ed6eef35d42497a47159
source_anchor: MIA achieves over 70% success rate in human-rated online interactions,
  representing 75%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:29+00:00'
  source_content_hash: ed6eef35d42497a47159af3dd7cb0afba8daef679ce0b4067c9e6fca4e9e8460
  reading_scope: full_text
---

# DeepMind技术报告：基于模仿学习与自监督的虚拟多模态交互智能体MIA

报告介绍在Unity构建的3D多房间Playhouse环境中训练多模态交互智能体MIA（Multimodal Interactive Agent）。数据通过语言游戏收集：setter根据提示设计任务、solver执行，共275676条训练回合、34399条测试回合，约2.94年总游戏时长。模型以ResNet编码96×72 RGB图像、子词嵌入编码语言，经4层多模态Transformer和两层1024维LSTM输出动作与语言策略；训练采用行为克隆加上一个判断视觉-语言嵌入是否匹配的对比自监督辅助损失，并使用每8步展开的分层移动策略。人类评估中MIA在非对抗交互中成功率超过70%，约为人类表现的75%。消融显示移除视觉、语言输入、对比损失或分层策略均导致性能下降；脚本探针任务上MIA在移动和抬起类任务表现最好，在物体相对定位和计数等复杂任务较弱。扩展实验表明增大模型（5M至121M参数）和数据量均提升人类评估得分；预训练MIA约12小时演示即可学会新名词（鼓）、约1小时演示即可学会新动词（清理）。

**阅读价值：**为具身多模态智能体研究提供一套完整方法参考：语言游戏式人类演示数据收集协议、行为克隆加跨模态对比损失的训练配方、分层动作架构设计，以及脚本探针任务与真人在线评估相结合的评测方案；其数据与模型规模扩展结果和少样本快速适应新名词/动词的结论可用于设计类似模仿学习智能体实验。

**证据与限制：**结果局限于Playhouse虚拟仿真环境和非对抗人类评估，感知与控制难度低于物理机器人；训练损失、脚本探针任务与真人评估相关性不严格，脚本评测指标本身存在设计缺陷（报告称计数任务评分修正可带来最多30%波动）；模型存在过拟合迹象，语言能力远弱于网络级文本模型；报告未涉及后续强化学习微调，所有数据来自当时官方报告。

[原文](https://arxiv.org/pdf/2112.03763)
