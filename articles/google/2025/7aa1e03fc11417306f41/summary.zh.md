---
article_id: 7aa1e03fc11417306f41
source_content_hash: b1a115401ee8f76be933ec699875a5b0049efb83e5baca459ee776d700c51396
generated_at: '2026-11-16T11:27:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b1a115401ee8f76be933
source_anchor: our system can perform millions of Quantum Echoes measurements in just
  tens of seconds
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:37+00:00'
  source_content_hash: b1a115401ee8f76be933ec699875a5b0049efb83e5baca459ee776d700c51396
  reading_scope: full_text
---

# Willow 的精度与测量速度如何支持可验证量子优势

博客介绍 Willow 超导量子硬件如何支持 Quantum Echoes：官方报告其105量子比特阵列的单比特门、纠缠门和读出保真度分别为99.97%、99.88%和99.5%，操作时间为数十至数百纳秒。系统可在数十秒内完成数百万次回波测量，项目累计达一万亿次；文章同时回顾超越经典计算、纠错原型和阈值以下纠错进展，下一目标为长寿命逻辑量子比特。

**阅读价值：**为理解量子算法对整机门精度、读出质量和测量吞吐量的共同要求提供具体硬件指标，也可用于梳理容错计算路线。

**证据与限制：**指标与测量规模来自官方报告，针对当时改进后的 Willow 系统；实现大型容错计算仍需性能和规模提升多个数量级，并开发成熟数百万个组件。

[原文](https://blog.google/innovation-and-ai/technology/research/quantum-hardware-verifiable-advantage)
