---
article_id: 11ae318b71577c393946
source_content_hash: d623e3901347a9c8e92b3c5dc32aed42df64d03bb224f35ca289a4bed39a4447
generated_at: '2026-12-16T12:54:05+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d623e3901347a9c8e92b
source_anchor: Compared with the previous-generation Doubao end-to-end speech model
  based on a half-duplex paradigm
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:54:05+00:00'
  source_content_hash: d623e3901347a9c8e92b3c5dc32aed42df64d03bb224f35ca289a4bed39a4447
  reading_scope: full_text
---

# Seeduplex：原生全双工语音交互与抗干扰

Seeduplex 采用“边说边听”的全双工框架，联合语音和语义判断回复、等待或处理打断。官方相对豆包此前半双工模型报告：复杂场景误响应和误打断率减半，过早响应率降40%，端点延迟约减250ms，打断响应延迟约减300ms；Endpoint MOS 和对话流畅度 MOS 分别增8%和12%。当时已全量上线豆包 App，A/B 测试中通话满意度绝对提升8.34%。

**阅读价值：**可用于设计语音助手的轮次控制、噪声与旁人对话抑制、用户停顿和插话处理，并参考其流式建模、训练及高并发工程优化维度。

**证据与限制：**指标主要为官方自报，比较基准和主观评测细节有限，A/B 结果不构成普遍因果保证。其打断响应略优于测试中的平均人际基线，但整体对话流畅度仍明显逊于真人。

[原文](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
