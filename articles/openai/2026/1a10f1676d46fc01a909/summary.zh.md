---
article_id: 1a10f1676d46fc01a909
source_content_hash: e72fdba738145031985f629b94e5c5de5cca515c2abbe307461fad94f48d95b3
generated_at: '2026-11-23T05:41:47+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e72fdba738145031985f
source_anchor: I argue for establishing perplexity (or, equivalently, cross-entropy
  loss) as a metric
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-23T05:41:47+00:00'
  source_content_hash: e72fdba738145031985f629b94e5c5de5cca515c2abbe307461fad94f48d95b3
  reading_scope: full_text
---

# OpenAI提出以困惑度作为AI进展与安全标准的共享指标

OpenAI博客文章认为现代AI发展的核心是在大量语料上训练压缩器/预测器，建议将困惑度（交叉熵损失）作为跨实验室比较模型进步与制定共享安全标准的指标。文中披露其内部预训练困惑度数据：GPT‑3.5约0.99（log-perplexity）、GPT‑4约0.91，低于0.8后出现网络安全与数学方面的能力跃升，模型在log-perplexity约0.76时开始产出突破性数学结果，作者推测0.68–0.7区间可能带来新的变革性能力，并提出基于困惑度设定行业共同发展上限的构想。

**阅读价值：**帮助读者理解OpenAI对预训练进展、涌现能力与AI安全限速框架的官方观点，以及文中列出的困惑度作为共享指标的四项局限：跨实验室难以直接比较、与具体任务脱节、不反映思维链等预训练之外进展、数据固有熵下限未知。

**证据与限制：**文中数字来自OpenAI内部数据集，其声称的能力阈值与2027年前预训练突破的推测属于作者观点，非必然因果；文中明确指出这些能力并非先验可由困惑度阈值预测。

[原文](https://openai.com/index/perplexity-and-intelligence)
