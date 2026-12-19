---
article_id: bb1464aabad937f897db
source_content_hash: c464243d605411b801995012eb68e4dcc18b2dca49c349829fdcc945735c5d65
generated_at: '2026-12-19T06:33:21+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c464243d605411b80199
source_anchor: Our prototype copies how humans research answers to questions online
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:33:21+00:00'
  source_content_hash: c464243d605411b801995012eb68e4dcc18b2dca49c349829fdcc945735c5d65
  reading_scope: full_text
---

# WebGPT：通过网页浏览提升语言模型的事实准确性

OpenAI 当时的博客介绍，对 GPT-3 进行微调，使其能用基于文本的网页浏览器回答开放式问题：模型可发出 Search、Find in page、Quote 等命令收集网页片段，并被要求引用来源以便人类核查事实。训练先用人类示范做行为克隆，再训练奖励模型，用强化学习或拒绝采样优化。在 ELI5 数据集上，最佳模型的回答在 56% 的情况下比人类示范者写的更受偏好，事实准确性相近；在 TruthfulQA 上优于 GPT-3，但仍落后于人类。

**阅读价值：**可用于了解早期将检索浏览、引用来源与人类反馈结合以降低模型幻觉的完整方法流程，以及训练时模型访问网络的部署与训练风险评估思路。

**证据与限制：**结果是官方自报的模型评测，事实准确性评估依赖人工判断来源可靠性；模型在分布外问题（如 TruthfulQA）上仍会引用不可靠来源并出现基本错误。该系统是当时的原型，浏览环境仅限 Bing 搜索 API 和已有链接，不代表当前产品能力。

[原文](https://openai.com/index/webgpt)
