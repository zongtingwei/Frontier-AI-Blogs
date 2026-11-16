---
article_id: 3ea3bac9ee3b3dff1905
source_content_hash: 40a8c9fa489a6afa3cd9a14a49e0cbd004d22b459e8f0ac582cdb07c7988368a
generated_at: '2026-11-16T12:48:01+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 40a8c9fa489a6afa3cd9
source_anchor: Max leverages extended test-time compute to iteratively reason, search
  and refine the final report
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:48:01+00:00'
  source_content_hash: 40a8c9fa489a6afa3cd9a14a49e0cbd004d22b459e8f0ac582cdb07c7988368a
  reading_scope: full_text
---

# Deep Research Max：自主研究代理的升级

博客介绍基于 Gemini 3.1 Pro 的两个研究代理：Deep Research 面向低延迟交互场景，Deep Research Max 利用扩展测试时计算进行迭代推理与检索，适合夜间批量生成尽调报告等异步任务。两者当时以 Public Preview 通过 Interactions API 的付费档提供，支持 MCP 数据源、文件上传、多模态输入、协作规划、原生图表生成及实时思维流输出。博客称相比 12 月版本，Max 咨询更多来源并更能识别细微差异，引用内部专家评测胜率图。

**阅读价值：**为需要深度研究报告与引用的分析、金融、生命科学场景提供两种代理的选型对比（速度与成本 vs 全面性），并说明 MCP、图表生成等能力边界。

**证据与限制：**性能提升基于内部专家评测与厂商自述；报告与图表质量未提供外部基准验证。

[原文](https://blog.google/innovation-and-ai/models-and-research/gemini-models/next-generation-gemini-deep-research)
