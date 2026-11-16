---
article_id: 763fc5b73a10c4ae65ef
source_content_hash: b2a025918ba761cebc6bbe5e83c8560a4152d14fcd34c71df947fdcaa2a31dda
generated_at: '2026-11-16T08:43:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b2a025918ba761cebc6b
source_anchor: a sparse yet remarkably capable mixture-of-experts (MoE) model with
  35 billion total parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:19+00:00'
  source_content_hash: b2a025918ba761cebc6bbe5e83c8560a4152d14fcd34c71df947fdcaa2a31dda
  reading_scope: full_text
---

# Qwen3.6-35B-A3B 开源：稀疏 MoE 模型的智能体编程能力评测与部署指南

博客介绍 Qwen3.6-35B-A3B 开源发布，为总参数 35B、激活参数仅 3B 的 MoE 模型。官方评测称其在 SWE-bench Verified 得 73.4、Terminal-Bench 2.0 得 51.5，超过前代 Qwen3.5-35B-A3B，接近 dense 的 Qwen3.5-27B；视觉语言基准多数与 Claude Sonnet 4.5 相当，RefCOCO 达 92.0。模型支持思考与非思考模式，可通过 Qwen Studio、Alibaba Cloud Model Studio API（qwen3.6-flash）或 Hugging Face、ModelScope 权重使用，并兼容 OpenClaw、Qwen Code、Claude Code 等编程助手。

**阅读价值：**用于了解该开源模型的规模、基准成绩与获取方式；文中提供 OpenAI 与 Anthropic 兼容 API 示例代码，以及接入 OpenClaw、Qwen Code、Claude Code 的具体配置步骤，可直接用于自托管或终端智能体编程环境搭建。

**证据与限制：**性能数据为官方自报评测，部分使用内部基准（如 QwenClawBench、QwenWebBench）与自选评测框架、判官模型，并修正了 SWE-bench Pro 部分任务，结果未必与第三方复现一致；评测为模型能力对比，不代表实际项目效果。

[原文](https://qwen.ai/blog?id=qwen3.6-35b-a3b)
