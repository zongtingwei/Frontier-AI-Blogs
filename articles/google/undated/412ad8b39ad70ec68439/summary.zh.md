---
article_id: 412ad8b39ad70ec68439
source_content_hash: f5bdea2010a7f7a4dd88c60397c1f8c0117aca4b3453d8c5206786c2da540c41
generated_at: '2026-11-24T06:26:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f5bdea2010a7f7a4dd88
source_anchor: FunctionGemma is a lightweight, open model from Google, built as a
  foundation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:02+00:00'
  source_content_hash: f5bdea2010a7f7a4dd88c60397c1f8c0117aca4b3453d8c5206786c2da540c41
  reading_scope: full_text
---

# FunctionGemma 模型卡：面向函数调用微调的 270M 轻量开源模型

报告介绍 FunctionGemma，一款基于 Gemma 3 270M 架构、专为函数调用（function calling）微调设计的轻量开源模型，由 Google DeepMind 发布。模型架构与 Gemma 3 相同但采用不同聊天格式，输入输出上下文均为 32K token，训练使用约 6T token，数据包括公开工具定义与工具使用交互（提示、函数调用、函数响应及澄清请求），知识截止日期为 2024 年 8 月。官方定位其非直接对话模型，需在单轮或多轮任务数据上微调后才能在特定领域获得最佳精度。基准方面，0-shot BFCL 系列成绩从 Simple 的 61.6 到 Live Parallel Multiple 的 20.8 不等。用 Mobile Actions 配方微调后，移动系统调用评估成绩从基座的 58% 提升至 85%。在 Samsung S25 Ultra CPU（dynamic_int8 量化、4 线程 LiteRT XNNPACK）上，两个示例用例的 1024 token 上下文达到约 1718–1743 tokens/s 的 prefill、约 125.9 tokens/s 的 decode、0.3 秒首 token 延迟，模型体积约 288 MB，峰值内存约 550 MB。报告还给出 Tiny Garden（语音控制游戏）与 Mobile Actions（Android 系统操作离线代理）两个示例，并附微调数据集与训练配方。安全评估覆盖儿童安全、内容安全与代表性伤害等类别，报告称相对此前 Gemma 模型有明显改进。

**阅读价值：**可用于了解小型模型在函数调用场景的微调与端侧部署路径：包括官方提供的 Mobile Actions 微调数据集与训练笔记本、端侧延迟和内存参考数据，以及在资源受限设备上构建离线函数调用代理的两种示范方案。

**证据与限制：**评测为厂商自报结果；BFCL 基线成绩显示并行与 Live 类任务准确率较低（20.8–39）；Mobile Actions 提升数据仅基于该特定数据集微调对比；安全测试仅使用英文提示；模型未针对直接对话用途设计，特定领域表现依赖任务数据微调。

[原文](https://ai.google.dev/gemma/docs/functiongemma/model_card)
