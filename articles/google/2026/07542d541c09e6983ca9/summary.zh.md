---
article_id: 07542d541c09e6983ca9
source_content_hash: 4696a7768c1c2875e133199b66d9ca9888c9687ac5fa79ed736647b4d2986869
generated_at: '2026-11-16T12:48:50+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 4696a7768c1c2875e133
source_anchor: can survive a radiation total ionizing dose greater than what they
  would receive during a five-year space mission
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:49+00:00'
  source_content_hash: 4696a7768c1c2875e133199b66d9ca9888c9687ac5fa79ed736647b4d2986869
  reading_scope: full_text
---

# Project Suncatcher 详解：把 TPU 送入太空做 AI 计算前的工程准备

博客介绍 Project Suncatcher 的技术准备：该长期研究项目探索太空能否承载可扩展机器学习基础设施，低地球轨道卫星可获得近持续日照，太阳能发电理论上最高可达地面八倍。首颗原型卫星将搭乘 SpaceX Transporter-18 与 Planet 合作发射。官方报告地面测试结果：Trillium TPU 在 UC Davis 质子束测试中表现出色，可承受超过五年太空任务的累计电离辐射剂量；卫星通过三轴振动测试，硬件承受了火箭发射频率的强烈振动。散热方面仅能用辐射散热器与热管组合，已在热真空舱测试；2027 年计划发射两颗卫星测试星间激光互连。

**阅读价值：**航天与数据中心工程读者可了解把商用 AI 芯片送入太空需验证的关键环节：发射振动、辐射耐受、真空散热和高带宽短距离激光链路，以及各环节的地面测试方法与结果。

**证据与限制：**辐射与振动结果为地面模拟测试的官方自报数据；激光互连精度和真实在轨表现要到 2027 年双星任务才能验证；八倍太阳能等数字为理论估计，属于早期研究愿景而非已实现能力。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-research/google-project-suncatcher-facts)
