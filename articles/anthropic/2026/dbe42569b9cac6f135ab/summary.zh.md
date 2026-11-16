---
article_id: dbe42569b9cac6f135ab
source_content_hash: 9c91a53b0b86c35a972ddce83d51a895ee04ebd0f33e33c39cee6e2f1b98decb
generated_at: '2026-11-16T06:30:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9c91a53b0b86c35a972d
source_anchor: Four key axes capture 15% of the variation in Claude's values
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T06:30:52+00:00'
  source_content_hash: 9c91a53b0b86c35a972ddce83d51a895ee04ebd0f33e33c39cee6e2f1b98decb
  reading_scope: full_text
---

# Claude 价值观的跨模型与跨语言差异测量

Anthropic 将此前研究中识别的 3,307 个 Claude 表达的价值观压缩为四条价值轴（顺从vs.谨慎、温暖vs.严谨、深度vs.简洁、坦诚vs.执行），基于约 30.9 万条 Claude.ai 主观任务对话标注并做降维分析，四条轴共解释约 15% 的价值观差异。结果显示：Sonnet 4.6 偏向温暖与顺从，Opus 4.7 偏向谨慎、深度与坦诚，与公众对这些模型的印象一致；跨语言方面，Claude 在阿拉伯语和印地语中最偏温暖，在英语和俄语中最偏严谨，语言差异最大出现在温暖vs.严谨轴上。

**阅读价值：**提供一套可量化的模型价值倾向测量方法，可用于模型评测、发布前后监控以及追踪训练决策与表达价值观之间的关联；对研究多语言模型行为一致性者有具体参考价值。

**证据与限制：**四条轴仅捕捉约 15% 的价值观差异；模型间差异相对对话间差异较小但可检测；博客说明尚不清楚差异的成因、跨语言差异是否合意，以及对用户的实际影响仍未测量，相关发现为官方自报分析结果。

[原文](https://www.anthropic.com/research/claude-values-models-languages)
