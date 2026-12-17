# Seeduplex：原生全双工语音交互与抗干扰

[字节豆包 博客索引](../../../../indexes/zh/bytedance/README.md) · [按年份浏览](../../../../indexes/zh/bytedance/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-09

Seeduplex 采用“边说边听”的全双工框架，联合语音和语义判断回复、等待或处理打断。官方相对豆包此前半双工模型报告：复杂场景误响应和误打断率减半，过早响应率降40%，端点延迟约减250ms，打断响应延迟约减300ms；Endpoint MOS 和对话流畅度 MOS 分别增8%和12%。当时已全量上线豆包 App，A/B 测试中通话满意度绝对提升8.34%。

### 用途

可用于设计语音助手的轮次控制、噪声与旁人对话抑制、用户停顿和插话处理，并参考其流式建模、训练及高并发工程优化维度。

### 证据与限制

指标主要为官方自报，比较基准和主观评测细节有限，A/B 结果不构成普遍因果保证。其打断响应略优于测试中的平均人际基线，但整体对话流畅度仍明显逊于真人。

[原文](https://seed.bytedance.com/en/blog/introducing-seed-full-duplex-speech-llm-attentive-listening-robust-interference-suppression-enabling-more-natural-interaction)
