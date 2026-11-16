---
article_id: 7a407cfc116fabba7dbc
source_content_hash: e57935a369d06b11a45e8f549eec6b34f57688a627e955708f64c6549823c2f8
generated_at: '2026-11-16T07:27:33+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e57935a369d06b11a45e
source_anchor: Even when configured with fewer Max Video Tokens, Seed1.8 still outperforms
  Seed1.5-VL
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:33+00:00'
  source_content_hash: e57935a369d06b11a45e8f549eec6b34f57688a627e955708f64c6549823c2f8
  reading_scope: full_text
---

# Seed1.8 通用 Agentic 模型官方发布

博客介绍字节跳动 Seed 于2025年12月18日正式发布通用 agentic 模型 Seed1.8，支持文本与图像输入，整合搜索、代码和 GUI Agent 能力，可完成信息检索、代码生成、GUI 交互和复杂工作流任务。模型支持三种思考模式，按任务复杂度自动调整处理方式，并优化图像编码的 token 数以提升推理效率；在视频理解上，官方报告称即使在较低 Max Video Tokens 配置下仍在多个长视频基准上超过 Seed1.5-VL。博客还列出 LLM 与 VLM 各项评测结果及未来在长期任务执行、长上下文与 agentic 记忆方面的规划。

**阅读价值：**可用于了解 Seed1.8 的能力构成、思考模式设计、评测基准覆盖及官方提供的模型主页与试用入口，便于对比其与 Seed1.5-VL 等前代模型在多模态和 agentic 任务上的差异。

**证据与限制：**各项成绩为厂商自报或引自公开技术报告（部分标记*、1、‡），WorldTravel 分数取五次尝试中最佳；评测细节与真实场景表现需参考模型卡独立验证。

[原文](https://seed.bytedance.com/en/blog/official-release-of-seed1-8-a-generalized-agentic-model)
