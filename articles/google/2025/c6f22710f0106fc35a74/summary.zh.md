---
article_id: c6f22710f0106fc35a74
source_content_hash: 773ff56ce533e9fa2edc06957af42f1a202c7ec303513f293e97b81a0199c509
generated_at: '2026-11-16T11:21:52+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 773ff56ce533e9fa2edc
source_anchor: Shared datasets will be used to improve and develop Google products
  and services
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:51+00:00'
  source_content_hash: 773ff56ce533e9fa2edc06957af42f1a202c7ec303513f293e97b81a0199c509
  reading_scope: full_text
---

# Google AI Studio 新增日志追踪与评测数据集导出

博客介绍 Google AI Studio 的日志与数据集功能：启用项目日志后，无需改代码即可记录已启用计费的 Cloud 项目中受支持的 GenerateContent 调用，包括成功和失败请求，并查看输入、输出、状态及工具使用。日志可导出为 CSV 或 JSONL 数据集，用于提示词调整、离线测试和 Batch API 批量评估；用户也可选择将特定数据集分享给 Google，用于产品改进及模型训练。

**阅读价值：**可将用户反馈追溯到具体模型交互，并把实际调用样本整理为可复用的评测基线，在部署前比较模型选择或应用逻辑变更。

**证据与限制：**当时日志功能本身免费且覆盖 Gemini API 可用地区，但要求项目已启用计费，并仅记录受支持的调用；分享数据集是可选操作，分享内容会用于 Google 产品开发与模型改进、训练。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-studio-logs-datasets)
