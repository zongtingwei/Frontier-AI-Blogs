---
article_id: d360ec57435cd2eade9b
source_content_hash: be564449cf510f559edb6fc74908d44d320079856b4011bd29118ff284836a91
generated_at: '2026-11-16T08:44:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: be564449cf510f559edb
source_anchor: the full-duplex speech understanding and generation framework enables
  Seed LiveInterpret 2.0 to interpret with a latency of just 2 to 3 seconds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:07+00:00'
  source_content_hash: be564449cf510f559edb6fc74908d44d320079856b4011bd29118ff284836a91
  reading_scope: full_text
---

# Seed LiveInterpret 2.0：端到端同声传译模型发布

字节跳动 Seed 发布端到端同声传译模型 Seed LiveInterpret 2.0，支持中英双向语音到语音翻译。模型采用全双工语音理解与生成框架，经持续训练、SFT 和基于质量与延迟奖励的强化学习训练，强化学习使延迟较 SFT 模型降低超过 20%。模型支持零样本实时语音克隆，并可根据语音清晰度自动调节输出节奏以平衡质量与延迟。

**阅读价值：**了解产品级同传模型的技术路线（CT+SFT+RL）与评测方法，可用于对比传统级联式同传系统的延迟与质量差异；模型可在火山引擎试用，技术报告见 arXiv。

**证据与限制：**评测数据主要来自 RealSI 数据集与内部数据集，由字节跳动组织人工评测，企业自报结果需独立验证；目前仅支持中英双向，多语言与复杂场景能力仍在扩展中。

[原文](https://seed.bytedance.com/en/blog/seed-liveinterpret-2-0-released-an-end-to-end-simultaneous-interpretation-model-featuring-ultra-high-accuracy-close-to-human-interpreters-low-latency-of-3-seconds-and-real-time-voice-cloning)
