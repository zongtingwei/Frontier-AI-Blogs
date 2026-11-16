---
article_id: 8adc4a3bae08f83543cd
source_content_hash: 1bd12ac09e652be63d643660200ddffa590b38ea2913e2767cde0839897ab4b0
generated_at: '2026-11-16T12:47:32+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 1bd12ac09e652be63d64
source_anchor: 'We are proud to unveil the latest additions to our Qwen1.5 language
  model series: Qwen1.5-32B and Qwen1.5-32B-Chat'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:47:32+00:00'
  source_content_hash: 1bd12ac09e652be63d643660200ddffa590b38ea2913e2767cde0839897ab4b0
  reading_scope: full_text
---

# Qwen1.5-32B 发布：介于 14B 与 72B 之间的中等规模模型

博客介绍 Qwen1.5 系列新增的 Qwen1.5-32B 与 Qwen1.5-32B-Chat，架构与系列一致并引入 GQA，定位为兼顾性能与显存/推理成本的中间尺寸。官方评测显示基础模型 MMLU 73.4、GSM8K 77.4、MATH 36.1、BBH 66.8，弱于 72B 但在多数任务上超过 Llama2-34B 和 Mixtral-8x7B；Chat 版 MT-Bench 8.30，与 72B 的 8.61 差距较小。博客还报告 12 种语言的多语言评测（平均 56.91）和 32K 上下文的 Needle in a Haystack 测试。

**阅读价值：**为受 72B 显存与推理成本限制、又需要超过 14B 能力（尤其 agent 场景）的用户提供折中选项；文中的 Base/Chat/多语言/长上下文数据可用于容量规划与模型替换对比。

**证据与限制：**分数为官方自报，与同规模及更大模型的对比基于其指定评测设置；长上下文仅报告 Needle in a Haystack 一项；部署和微调用法需参考 Qwen1.5 主博客。

[原文](https://qwenlm.github.io/blog/qwen1.5-32b)
