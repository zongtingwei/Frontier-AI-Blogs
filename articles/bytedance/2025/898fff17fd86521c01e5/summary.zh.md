---
article_id: 898fff17fd86521c01e5
source_content_hash: 339ae55ed3e860f6411e9c14c468ef659a2ed11442e56c65ea07aa7c696b6cda
generated_at: '2026-12-16T12:54:10+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 339ae55ed3e860f6411e
source_anchor: The framework performs unified modeling for speech generation and understanding,
  ultimately achieving multimodal input and output
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:10+00:00'
  source_content_hash: 339ae55ed3e860f6411e9c14c468ef659a2ed11442e56c65ea07aa7c696b6cda
  reading_scope: full_text
---

# 豆包端到端实时语音模型技术与评测

博客介绍当时随豆包APP 7.2.0开放的实时语音模型，以语音与文本联合建模统一理解和生成，支持多模态输入输出、情绪承接、复杂声音控制、联网应答及低延迟打断，并在后训练中加入安全机制。团队对27名外部测试者、270个话题组的逾800通中文数据进行评测，报告总体满意度4.36分，GPT-4o为3.18分。

**阅读价值：**为端到端语音对话的数据构建、预训练与后训练、情感表达和实时交互设计提供案例，并给出对比评测的维度与样本信息。

**证据与限制：**评测由团队开展，样本仅27人、年龄21至33岁且以中文为主，不能代表所有用户或语言。模型当时主要支持中文，英语和多语种能力有限，仅覆盖少量方言口音，安全性仍需长期研究。

[原文](https://seed.bytedance.com/en/blog/doubao-realtime-voice-model-is-available-upon-release-high-eq-and-iq)
