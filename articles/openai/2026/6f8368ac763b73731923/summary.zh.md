---
article_id: 6f8368ac763b73731923
source_content_hash: 319a4f97c720b07408ece5161bd5df042ff07b4b34dac9cf6fcc398341324e69
generated_at: '2026-12-29T00:39:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 319a4f97c720b07408ec
source_anchor: GPT‑5.6 Sol scored 13.3% with the standard harness. After enabling
  retained reasoning and compaction
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-29T00:39:16+00:00'
  source_content_hash: 319a4f97c720b07408ece5161bd5df042ff07b4b34dac9cf6fcc398341324e69
  reading_scope: full_text
---

# GPT‑5.6 开发者指南：模型选择与 API 架构降低代理成本

博客介绍 GPT‑5.6 模型家族以更低成本实现高性能代理能力：小模型 Luna 和 Terra 在 BrowseComp 上以 $1.33 取得 84.04%，接近此前 GPT‑5.5（Extra High）$33.27 的 84.36%。Responses API 新增三项能力：跨调用保留推理并用 compaction 压缩长对话、原生多代理编排、程序化工具调用（模型写 JavaScript 在上下文窗口外处理工具输出）。博客报告在 ARC‑AGI‑3 上启用保留推理与 compaction 后，GPT‑5.6 Sol 得分从 13.3% 升至 38.3%，输出 token 约减少 6 倍。

**阅读价值：**为构建代理的开发者提供具体选型与架构方法：高吞吐或延迟敏感步骤可改用 Terra/Luna 等小模型并调低推理档位；通过 prompt 缓存（TTL 至少 30 分钟、可设缓存断点与 prompt_cache_key）、多代理并行和程序化工具调用降低成本与延迟。

**证据与限制：**性能与成本数据为 OpenAI 官方基准测试和生产测试中的创业公司自报结果，模型与 API 能力均为博客发布时的情况；ARC‑AGI‑3 分数提升依赖于特定 harness 设置，不同工作负载的实际收益需自行验证。

[原文](https://openai.com/index/builders-guide-to-gpt-5-6)
