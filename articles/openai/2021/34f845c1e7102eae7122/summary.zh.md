---
article_id: 34f845c1e7102eae7122
source_content_hash: f513aab03c5c609e17937d1c5a5e06464dc4f30cd8371a75b1695bca2b4f8a56
generated_at: '2026-12-19T06:33:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f513aab03c5c609e1793
source_anchor: we generate 100 candidate solutions and then select the solution that
  is ranked highest
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:21+00:00'
  source_content_hash: f513aab03c5c609e17937d1c5a5e06464dc4f30cd8371a75b1695bca2b4f8a56
  reading_scope: full_text
---

# 训练验证器求解小学数学应用题并发布GSM8K数据集

博客介绍OpenAI训练验证器评估模型生成解答的正确性：测试时生成100个候选解，由验证器选出排名最高的答案，准确率约为微调GPT-3的两倍。同时发布GSM8K数据集，包含8.5K道小学数学应用题，每题需2至8步，仅涉及加减乘除等基本运算，答案用自然语言书写。

**阅读价值：**可用于了解验证器方法的基本机制及其适用条件：当训练数据足够大时验证带来明显性能提升，6B参数验证器略优于175B参数微调模型；数据过小时验证器会通过记忆最终答案而过拟合。

**证据与限制：**结果为当时博客报告的模型评测表现，仅限小学数学应用题范围，未涉及临床或湿实验验证；小样本人类对照仅来自9至12岁儿童约60%的测试得分，属于参考性对比。

[原文](https://openai.com/index/solving-math-word-problems)
