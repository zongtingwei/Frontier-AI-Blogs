---
article_id: 7d0e3d7f689e7aa5c9cc
source_content_hash: c28ead0bea5115441235fc34d26a8d340a4f69349683e1a2f55f00a9c097a117
generated_at: '2026-11-16T11:21:36+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c28ead0bea5115441235
source_anchor: Gemini 3 Flash delivers frontier-class performance on PhD-level reasoning
  and knowledge benchmarks like GPQA Diamond
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:36+00:00'
  source_content_hash: c28ead0bea5115441235fc34d26a8d340a4f69349683e1a2f55f00a9c097a117
  reading_scope: full_text
---

# Gemini 3 Flash 的推理表现、开发用途与调用成本

博客介绍面向多模态、编码与智能体任务的 Gemini 3 Flash，官方报告 GPQA Diamond 得分90.4%、无工具 HLE 得分33.7%、SWE-bench Verified 得分78%。文章引用 Artificial Analysis，称其速度为2.5 Pro的3倍；当时每百万输入及输出 token 分别收费0.50和3美元，音频输入为1美元。模型还支持通过代码执行处理视觉输入，并展示游戏生成、深伪分析和文档分析案例。

**阅读价值：**可作为比较推理、编码能力与调用成本的选型参考；重复上下文和异步任务可分别评估缓存与 Batch API 的适用性。

**证据与限制：**基准成绩不等于具体业务效果；3倍速度来自所引用评测，Resemble AI 的4倍多模态分析提速属于客户案例。缓存降低90%成本有重复 token 使用门槛，Batch API 的50%节省适用于异步处理；价格与接入渠道均为当时信息。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/build-with-gemini-3-flash)
