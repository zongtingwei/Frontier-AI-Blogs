---
article_id: a144cef2d7f1c1df3ccc
source_content_hash: 1e99f1c7bab3b6df74df9b30e9fe331231852f594d16c59486904b9fc8c2d2de
generated_at: '2026-11-16T13:04:33+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 1e99f1c7bab3b6df74df
source_anchor: Every five minutes, our cloud-based AI pulls a snapshot of the data
  center cooling system from thousands of sensors
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:04:32+00:00'
  source_content_hash: 1e99f1c7bab3b6df74df9b30e9fe331231852f594d16c59486904b9fc8c2d2de
  reading_scope: full_text
---

# 以安全为先的AI数据中心自主冷却控制

Google与DeepMind介绍了一套直接控制数据中心冷却的云端AI系统。系统每五分钟读取数千个传感器的数据，用深度神经网络预测操作影响，在安全约束和本地控制系统双重校验后执行，并始终允许操作员退出AI控制。博客称，部署数月后平均节能约30%，九个月内性能提升从12%改善到约30%。

**阅读价值：**可用于参考AI在工业控制中的闭环设计，包括不确定性筛选、双层安全验证、人机切换和受限优化。

**证据与限制：**节能数字来自Google数据中心及博客展示的指标，属于官方报告；系统运行范围被刻意限制，结果不能直接外推到其他工业场景。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/global-network/safety-first-ai-autonomous-data-center-cooling-and-industrial-control)
