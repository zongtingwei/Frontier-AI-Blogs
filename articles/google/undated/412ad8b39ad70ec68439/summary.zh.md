---
article_id: 412ad8b39ad70ec68439
source_content_hash: 181a0699bf901aa0047bce85022793cac5f01743c483c9f5e586df3b3fea1ec3
generated_at: '2026-11-16T15:49:05+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 181a0699bf901aa0047b
source_anchor: Built on the Gemma 3 270M model and with the same research
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:05+00:00'
  source_content_hash: 181a0699bf901aa0047bce85022793cac5f01743c483c9f5e586df3b3fea1ec3
  reading_scope: full_text
---

# FunctionGemma 模型卡：基于 Gemma 3 270M 的函数调用专用小模型

报告介绍 FunctionGemma，一个基于 Gemma 3 270M 架构、专为函数调用训练的轻量开放模型。模型不支持直接对话用途，官方定位为微调基础，需在单轮或多轮任务数据上微调后在特定领域达到最佳精度；输入输出上下文均为 32K token。训练使用 6T token，含公开工具定义与工具使用交互数据，知识截止日期为 2024 年 8 月，训练硬件为 TPU，软件为 JAX 与 ML Pathways。基准方面，0-shot BFCL 测试中 Simple 61.6、Parallel 39、Irrelevance 73.7 等；在 Mobile Actions 数据集微调后，移动系统调用正确率从基座 58% 提升至 85%。端侧评测使用 Samsung S25 Ultra CPU（LiteRT XNNPACK、4 线程、dynamic_int8 量化），Mobile Actions 与 Tiny Garden 两用例模型大小约 288 MB、峰值内存约 550 MB、decode 速度约 126 token/秒。安全评估覆盖儿童安全、内容安全与代表性伤害，相较此前 Gemma 模型有改进。

**阅读价值：**适合需要在笔记本、桌面或自有云端等资源受限环境中部署小型函数调用模型的开发者；报告提供的 Mobile Actions 微调配方与端侧延迟、内存数据可用于评估离线设备代理方案的可行性。

**证据与限制：**基座模型函数调用能力有限（部分 BFCL Live 项目低于 37），需针对具体领域微调；安全评估仅使用英文提示且未开启安全过滤器；端侧性能数据仅基于 Samsung S25 Ultra 单一设备与特定量化方案；模型非知识库，可能生成错误或过时信息。

[原文](https://ai.google.dev/gemma/docs/functiongemma/model_card)
