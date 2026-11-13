---
article_id: f3fa4bc0e5def4830999
source_content_hash: 1226fbb34d2b6be8f6db2085905196786d821e567eaaa909900a8377f9207513
generated_at: '2026-11-13T07:36:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: fa6577cae62386
source_anchor: Training Claude to count pixels accurately was critical. Without this
  skill, the model finds it difficult
validation: schema, Chinese text, exact source anchor, source version
---

# 计算机操作模型的开发过程

文章介绍 Claude 3.5 Sonnet 当时公开测试的计算机操作能力：模型读取截图、判断像素位置，再通过工具移动鼠标和输入文字，并从少量简单软件训练中泛化到其他任务。官方报告其 OSWorld 成绩为14.9%，仍远低于人类约70%至75%的水平，同时讨论提示注入、滥用监测，以及操作缓慢、容易出错和截图遗漏短暂事件等问题。

**阅读价值：**提供从视觉理解到界面操作的研发思路，并帮助开发者识别截图式代理的可靠性瓶颈与安全测试重点。

**证据与限制：**结果对应当时模型和特定评测；ASL-2 属于官方风险评估，不代表不存在操作风险，演示中的泛化也不等于通用软件任务可靠完成。

[原文](https://www.anthropic.com/news/developing-computer-use)
