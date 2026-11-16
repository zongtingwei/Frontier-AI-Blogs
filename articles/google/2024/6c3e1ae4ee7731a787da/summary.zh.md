---
article_id: 6c3e1ae4ee7731a787da
source_content_hash: 7cdd4f115a8c5edc568380816651f4215390828b8e2819481bbe3ea7356358cf
generated_at: '2026-11-16T11:22:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7cdd4f115a8c5edc5683
source_anchor: Available in both 9 billion (9B) and 27 billion (27B) parameter sizes
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:27+00:00'
  source_content_hash: 7cdd4f115a8c5edc568380816651f4215390828b8e2819481bbe3ea7356358cf
  reading_scope: full_text
---

# Gemma 2 发布：9B、27B 模型与部署工具

博客宣布发布 9B 和 27B 两种 Gemma 2，采用重新设计的架构，官方报告其性能和推理效率优于上一代。27B 被设计为可在单个 TPU 主机或单张 A100 80GB、H100 GPU 上高效进行全精度推理，并支持多种框架及量化本地运行。文章还介绍 Gemma 许可、微调与检索增强生成示例、模型比较工具及安全评估；Vertex AI 部署和 2.6B 版本当时仍属后续计划。

**阅读价值：**可用于初步比较模型规模与硬件需求，并查找微调、检索增强生成、跨模型评估和权重获取的工具入口。

**证据与限制：**性能与安全优势来自官方报告，所给正文未列出具体分数、吞吐量或成本测量；商业使用仍受 Gemma 许可约束，计划中的功能不能视为当时已交付。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/google-gemma-2)
