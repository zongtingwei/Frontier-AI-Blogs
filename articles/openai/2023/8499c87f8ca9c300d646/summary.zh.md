---
article_id: 8499c87f8ca9c300d646
source_content_hash: f750080ce1820b1831310bb3ce0815bc9d837f0f0f778ea02a325a30fe20bbaa
generated_at: '2026-12-18T01:56:42+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f750080ce1820b183131
source_anchor: Early tests have shown a fine-tuned version of GPT‑3.5 Turbo can match,
  or even outperform
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:42+00:00'
  source_content_hash: f750080ce1820b1831310bb3ce0815bc9d837f0f0f778ea02a325a30fe20bbaa
  reading_scope: full_text
---

# GPT‑3.5 Turbo 微调功能与 API 更新介绍

博客介绍 GPT‑3.5 Turbo 的监督微调功能开放，开发者可用自有数据定制模型。官方称早期测试中微调后的 GPT‑3.5 Turbo 在某些窄任务上可达到或超过 base GPT‑4 水平；微调可用于提升指令遵循、稳定输出格式（如生成 JSON）、定制语气，并可把指令内化到模型中以缩短提示词，早期测试者最多减少 90% 提示长度，且支持 4k tokens。同时官方报告了替代 GPT‑3 原始模型的 babbage-002 和 davinci-002，以及新端点 /v1/fine_tuning/jobs 取代旧 /v1/fine-tunes（后者于 2024 年 1 月 4 日关闭）。

**阅读价值：**可了解当时微调的典型用途（可控性、格式化、语气）、定价结构（训练 $0.008/1K tokens，输入 $0.012/1K，输出 $0.016/1K）以及端点迁移与旧模型停用时间表，便于评估是否采用微调及估算成本。

**证据与限制：**文中“超过 GPT‑4”与“减少 90% 提示”均来自官方早期测试者自报，未附评测细节，仅适用于特定窄任务；GPT‑4 微调、function calling 和 gpt-3.5-turbo-16k 支持当时仅承诺于今秋推出，不代表后续实际状态。数据隐私表述以 OpenAI 当时政策为准。

[原文](https://openai.com/index/gpt-3-5-turbo-fine-tuning-and-api-updates)
