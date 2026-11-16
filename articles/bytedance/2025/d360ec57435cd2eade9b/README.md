# Seed LiveInterpret 2.0：端到端同声传译模型发布

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-07-24

字节跳动 Seed 发布端到端同声传译模型 Seed LiveInterpret 2.0，支持中英双向语音到语音翻译。模型采用全双工语音理解与生成框架，经持续训练、SFT 和基于质量与延迟奖励的强化学习训练，强化学习使延迟较 SFT 模型降低超过 20%。模型支持零样本实时语音克隆，并可根据语音清晰度自动调节输出节奏以平衡质量与延迟。

### 用途

了解产品级同传模型的技术路线（CT+SFT+RL）与评测方法，可用于对比传统级联式同传系统的延迟与质量差异；模型可在火山引擎试用，技术报告见 arXiv。

### 证据与限制

评测数据主要来自 RealSI 数据集与内部数据集，由字节跳动组织人工评测，企业自报结果需独立验证；目前仅支持中英双向，多语言与复杂场景能力仍在扩展中。

[原文](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning)
