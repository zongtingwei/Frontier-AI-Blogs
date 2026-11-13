---
article_id: b9406ae170bd91336ab3
source_content_hash: 8a548a2803aa91b7f9437e8a928d0a944907bbf786c5491c18ede362e881edd9
generated_at: '2026-11-13T06:36:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d313c30f7c20f2
source_anchor: we normalized the results using each accelerator’s published chip power
  rating.
validation: schema, Chinese text, exact source anchor, source version
---

# Jalapeño 首批测试结果：OpenAI 报告推理速度与能效提升

文章报告 OpenAI 自研推理芯片 Jalapeño 的首批测试：在 InferenceX 的三个公开模型工作负载上，按芯片额定功耗归一化后，峰值每瓦吞吐量为对比系统的1.5至1.9倍，端到端延迟约为其1/1.7至1/3.6。文章将优势归于芯片、内存、网络及软件协同设计，并介绍 AI 辅助设计和内核优化；当时计划年底前开始部署，仍在进行生产认证与规模化准备。

**阅读价值：**提供同时考察吞吐量、功耗和交互延迟的硬件评估视角，并说明预填充、解码及数据移动如何影响端到端推理性能。

**证据与限制：**结果为官方测试，受模型、精度、负载和对比系统配置限制；每瓦指标按芯片额定功耗计算，不等于整机实测能效，局部内核加速也不等于全模型加速。

[原文](https://openai.com/index/jalapeno-first-results)
