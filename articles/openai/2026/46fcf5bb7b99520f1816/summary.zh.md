---
article_id: 46fcf5bb7b99520f1816
source_content_hash: c5d3ed67db5a28a6bc5984095dc34028593b519218371022d2d4daffb5f27893
generated_at: '2026-11-13T06:31:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4cd003dc1bcb2d
source_anchor: Patching the connection pool to use FIFO reuse broke this feedback
  loop
validation: schema, Chinese text, exact source anchor, source version
---

# 快速扩展在线存储，为超过十亿 ChatGPT 用户提供服务

文章回顾 Habitat 从 Python 客户端库演进为独立存储服务，以集中管理部署、权限和可观测性，并通过事件循环监测、连接复用调整和 Envoy 缓解尾延迟及连接压力。其受限 NoSQL API 使请求成本更可预测，复杂查询则通过 CDC 分流至 Rockset。官方称2026年第二季度两名工程师借助 Codex 与 GPT-5.5 完成 Rust 重写，CPU 和内存效率分别提升至原来的6倍与15倍。

**阅读价值：**提供可操作的高吞吐服务排障案例，涵盖 asyncio 调度延迟、LIFO 连接复用反馈循环，以及在线存储与复杂查询的隔离。

**证据与限制：**规模和性能来自内部报告，未给出完整基准方法；Python 服务峰值超过每秒2000万请求，平台总量超过7000万，口径不同，收益也不能直接外推至其他系统。

[原文](https://openai.com/index/scaling-storage-one-billion-users-part-one)
