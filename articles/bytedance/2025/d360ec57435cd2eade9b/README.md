# Seed LiveInterpret 2.0：低延迟端到端中英同传

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-24

博客介绍端到端中英双向同传模型Seed LiveInterpret 2.0：全双工框架边听边译，支持零样本声音克隆，并经持续训练、人工标注微调和奖励模型强化学习平衡质量与延迟。官方报告多人会议准确率超过70%、单人演讲超过80%，语音到语音平均得分66.3、延迟2.53秒；当时已发布技术报告并在火山引擎开放。

### 用途

为中英会议同传、跨语言语音交互及质量—延迟联合评测提供模型设计与训练流程参考。

### 证据与限制

成绩来自官方在RealSI十个领域及公开、内部句子级数据上的评测；66.3是含准确率、延迟、语速、发音和流利度的综合分，并非单纯准确率。当时仅支持中英双向，极复杂场景和声音稳定性仍待改进。

[原文](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning)
