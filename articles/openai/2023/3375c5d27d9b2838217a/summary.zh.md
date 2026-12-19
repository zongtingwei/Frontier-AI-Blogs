---
article_id: 3375c5d27d9b2838217a
source_content_hash: 8f3d3e34022c8ef1166c5c855e5f2e603fdf9e58e6e99bd1acb9f4341980aaa6
generated_at: '2026-12-19T06:33:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8f3d3e34022c8ef1166c
source_anchor: it passes a simulated bar exam with a score around the top 10% of test
  takers
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:12+00:00'
  source_content_hash: 8f3d3e34022c8ef1166c5c855e5f2e603fdf9e58e6e99bd1acb9f4341980aaa6
  reading_scope: full_text
---

# GPT-4 发布：多模态能力、基准评测与安全措施官方介绍

OpenAI 介绍 GPT-4，这是一个接受图像和文本输入、输出文本的大型多模态模型。在模拟律师资格考试中得分约为考生前 10%，而 GPT-3.5 约为后 10%；在 26 种语言中的 24 种里，其 MMLU 表现超过 GPT-3.5 的英文成绩。模型经 6 个月对齐迭代，内部对抗性事实性评测比最新 GPT-3.5 高 40%，对违禁内容请求的响应倾向比 GPT-3.5 降低 82%，敏感请求合规响应提高 29%。文本输入通过 ChatGPT Plus（有用量上限）和 API 提供，图像输入当时仅为研究预览，先与 Be My Eyes 单一合作伙伴试用。

**阅读价值：**了解 GPT-4 当时的能力范围、基准成绩、API 定价与上下文长度（8192/32768 tokens）、可预测扩展方法及 OpenAI Evals 评估框架的用途。

**证据与限制：**模型仍会产生幻觉事实和推理错误，知识截止于 2021 年 9 月，不从经验中学习，高保障场景需人工审查等补充措施；训练后校准下降，且仍存在越狱可能；基准测试中考题有少数在训练中出现过，官方称结果具代表性但需参照技术报告细节。

[原文](https://openai.com/index/gpt-4-research)
