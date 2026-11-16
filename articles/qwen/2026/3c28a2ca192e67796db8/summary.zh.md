---
article_id: 3c28a2ca192e67796db8
source_content_hash: d3734e0c60c059efb7dfbbafca99a5c803a6e47da0f2595189af5106b17387d2
generated_at: '2026-11-16T08:43:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3734e0c60c059efb7df
source_anchor: The reranker takes a (query, document) pair as input
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:34+00:00'
  source_content_hash: d3734e0c60c059efb7dfbbafca99a5c803a6e47da0f2595189af5106b17387d2
  reading_scope: full_text
---

# Qwen3-VL-Embedding 与 Qwen3-VL-Reranker：多模态检索模型发布

博客介绍 Qwen 团队基于 Qwen3-VL 基础模型发布的 Qwen3-VL-Embedding 与 Qwen3-VL-Reranker 系列，提供 2B 和 8B 两种规格，统一处理文本、图像、截图和视频输入。Embedding 模型采用双塔架构，取 [EOS] token 隐状态作为语义向量；Reranker 采用单塔交叉编码，通过预测 yes/no token 概率输出相关度分数。官方报告 8B Embedding 在 MMEB-v2 上超越此前开源模型和商业模型服务，8B Reranker 在多数检索任务上表现最佳；纯文本多语种 MMTEB 上与同尺寸纯文本 Qwen3-Embedding 存在差距，但与同尺寸其他模型相比仍有竞争力。

**阅读价值：**了解两阶段多模态检索（Embedding 召回 + Reranker 精排）的架构设计与基准表现，获取模型规格（32K 序列长度、支持量化和 MRL、指令感知、30+ 语言）以及可直接参考的 Python 用法示例，适合需要构建图文、视频、视觉文档检索系统的开发者选型和集成。

**证据与限制：**评测结果为官方自报，主要基于 MMEB-v2、MMTEB、JinaVDR、ViDoRe v3 基准；模型在纯文本多语言检索上弱于同尺寸纯文本模型。具体部署效果、开源许可证细节及生产环境可用性需查阅模型仓库确认。

[原文](https://qwen.ai/blog?id=qwen3-vl-embedding)
