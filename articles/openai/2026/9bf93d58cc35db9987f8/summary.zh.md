---
article_id: 9bf93d58cc35db9987f8
source_content_hash: 1ff761410c0cb5794a5f152542cb39660dde4899c18a524269abaf5a253bbe04
generated_at: '2026-11-13T06:22:49+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8d2d8ad350a3c6
source_anchor: 'Each configuration performed the same task: collecting six fields
  for each of 32 books'
validation: schema, Chinese text, exact source anchor, source version
---

# Asana 报告：优化后的 GPT‑6.1 Sol 浏览器测试将模型成本降至原方案约 1/76

文章介绍 Asana 使用 Codex 中的 GPT‑6 Astra 开展浏览器智能体实验，通过缓存浏览历史、增加文本保留量和批量删除截图优化工作流。在固定目录采集任务的 144 次测试中，优化后的 GPT‑6.1 Sol 平均估算模型成本为 0.47 美元、耗时约四分钟；相对原 Model B 生产配置，官方报告成本降至约 1/76、速度提升约五倍。

**阅读价值：**提供可复用的成本优化思路：将历史裁剪与缓存命中一起设计，并通过控制变量实验同时检查成本、耗时和答案正确性。

**证据与限制：**结果来自企业案例，任务仅为采集 32 本书的六个字段，每种配置重复三次；76 倍包含工作流和模型更换的共同影响，基线还有未完成运行，费用仅为估算模型成本。

[原文](https://openai.com/index/asana-browser-agent)
