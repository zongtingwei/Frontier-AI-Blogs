---
article_id: 6c478793ad50e2d4bb92
source_content_hash: feb660294ae0b087a81d2755aa3ef5c31ca8fc956a223d16cf53e40af889e335
generated_at: '2026-12-18T01:56:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: feb660294ae0b087a81d
source_anchor: the assisted group finds 50% more flaws than the control group
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:56:52+00:00'
  source_content_hash: feb660294ae0b087a81d2755aa3ef5c31ca8fc956a223d16cf53e40af889e335
  reading_scope: full_text
---

# OpenAI 研究博客：AI 撰写的批判帮助人类发现摘要缺陷

OpenAI 用监督学习训练“批判写作”模型，对短故事、维基百科等文本的主题式摘要指出缺陷。实验中，看到 8 条模型批判的评估者比无辅助对照组多发现约 50% 的摘要缺陷；对故意埋入误导性缺陷的摘要，发现率从 27% 升至 45%。博客还报告更大模型更擅长自我批判，并能据此改进自身输出，但模型辨别缺陷的能力强于表达批判的能力，且该差距未随规模缩小。

**阅读价值：**了解 AI 批判如何提升人类评估 AI 输出的能力，以及自我批判能力随模型规模的变化规律，可用于思考人类监督 AI 的辅助方法设计。

**证据与限制：**博客介绍的是当时实验结果：主题式摘要本身对人类不算困难任务，评估一份摘要约需 10 分钟；批判-辨别差距问题当时未解决。结果限于该摘要任务，未在更难任务上验证。

[原文](https://openai.com/index/critiques)
