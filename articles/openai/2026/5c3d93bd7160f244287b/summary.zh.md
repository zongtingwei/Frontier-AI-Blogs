---
article_id: 5c3d93bd7160f244287b
source_content_hash: fc0ac1bfd261604e788741ffc0039719bd3a2c559f9f70b2831621330dbc3d1a
generated_at: '2026-11-13T06:59:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c57098481c57ff
source_anchor: The relay does not decrypt media, run ICE state machines, or participate
  in codec negotiation.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI 如何大规模提供低延迟语音 AI

文章介绍 OpenAI 为实时语音重构 WebRTC 基础设施，将轻量 UDP 中继与持有完整协议状态的 transceiver 分离，以适配 Kubernetes 扩缩容并缩小公网端口范围。中继利用 ICE ufrag 中的路由信息定位会话所属实例，后续按缓存转发；全球入口与就近信令路由缩短接入路径，同时保持客户端标准协议行为。官方还介绍了 Go 实现中的端口复用、线程绑定和低分配优化。

**阅读价值：**为一对一实时音频服务提供架构参考，尤其有助于理解首包路由、会话归属、全球接入与容器化部署之间的约束。

**证据与限制：**设计主要针对一对一、低延迟敏感的流量，多方通话仍可能适合 SFU；文章没有给出具体延迟降幅，中继也保留短期映射与缓存，并非完全无状态。

[原文](https://openai.com/index/delivering-low-latency-voice-ai-at-scale)
