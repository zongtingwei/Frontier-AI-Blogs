---
article_id: 39305e45dcf4de610481
source_content_hash: 3b2db1ad1777a84ff5fc3b77cddec3eec3c3556021ace8c768143ff435094ac6
generated_at: '2026-12-23T01:39:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3b2db1ad1777a84ff5fc
source_anchor: language models hallucinate because standard training and evaluation
  procedures reward guessing over acknowledging uncertainty
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:52+00:00'
  source_content_hash: 3b2db1ad1777a84ff5fc3b77cddec3eec3c3556021ace8c768143ff435094ac6
  reading_scope: full_text
---

# 为什么语言模型会产生幻觉：训练与评测激励问题分析

OpenAI 的研究论文认为，语言模型产生幻觉是因为标准训练和评测程序奖励猜测而非承认不确定。只按准确率计分的评测使模型倾向于瞎猜，例如在 SimpleQA 评测中 OpenAI o4-mini 准确率 24%、错误率 75%，而 gpt-5-thinking-mini 准确率 22%、弃答率 52%、错误率仅 26%。论文还从预训练的下一词预测机制解释幻觉来源：拼写等规律性模式可随规模消失，而宠物生日这类任意低频事实无法从模式预测，故产生幻觉。

**阅读价值：**帮助读者理解幻觉产生的统计机制与评测激励问题，可用于设计评测评分方案：对自信错误加大惩罚、对恰当表达不确定给予部分得分。文中澄清了若干常见误解，如幻觉不可避免、仅靠提高准确率即可消除等。

**证据与限制：**主要观点来自 OpenAI 的研究论文与官方分析，属机制解释和评测改进建议，具体效果依赖于后续实际改造主流评测计分方式。SimpleQA 数据为官方报告的模型对比，不代表所有评测和实际使用场景的表现。

[原文](https://openai.com/index/why-language-models-hallucinate)
