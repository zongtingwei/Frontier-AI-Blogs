---
article_id: 898fff17fd86521c01e5
source_content_hash: bf315d2c023a612db7c1bcedc77fb9142757bd94b06597d3395deec26e28f145
generated_at: '2026-11-16T08:44:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bf315d2c023a612db7c1
source_anchor: collected over 800 data points in Chinese across 270 topic groups
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:44:41+00:00'
  source_content_hash: bf315d2c023a612db7c1bcedc77fb9142757bd94b06597d3395deec26e28f145
  reading_scope: full_text
---

# 豆包实时语音模型发布：端到端语音对话介绍

博客介绍豆包实时语音模型于2025年1月20日发布并上线豆包APP 7.2.0版本。该模型为语音理解与生成一体的端到端系统，替代ASR-LLM-TTS级联方案，支持语音控制、角色扮演、唱歌及低延迟可打断对话。官方自测中数十名测试者给出800多条中文数据，总体满意度4.36/5，高于GPT-4o的3.18分。

**阅读价值：**了解当时端到端语音对话模型的技术路线（语音-文本联合建模、多模态交错预训练与RL后训练）、与级联方案的功能差异，以及官方满意度评测的设计维度（拟人度、有用性、情商、稳定性、流畅度）。

**证据与限制：**评测为字节跳动自报结果，样本仅27名21-33岁中国测试者，非第三方验证。模型主要支持中文，英语对话之外不支持多语言，方言口音支持有限，安全性需长期投入，功能现状以官方后续信息为准。

[原文](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq)
