---
article_id: 7dc581be021e92a6909b
source_content_hash: 7b2917b21f78906ee01bca9e124f6a479baee51e9363bbb12377a257bf9e50f7
generated_at: '2026-11-16T11:12:26+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 7b2917b21f78906ee01b
source_anchor: If the system is unable to form an answer that can be
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:26+00:00'
  source_content_hash: 7b2917b21f78906ee01bca9e124f6a479baee51e9363bbb12377a257bf9e50f7
  reading_scope: full_text
---

# GopherCite：让语言模型用核验引文支持回答

GopherCite 用 Google Search 查找网页并引用支持事实陈述的具体片段，无法形成有证据支持的回答时会说“不知道”。模型依据人类偏好进行监督学习和 RLHP；付费用户研究中，其对事实查询给出正确且证据满意的回答约80%，对 Reddit 解释类问题约67%，允许拒答后所选回答表现明显提升。但面对诱导复述网络虚构或误解的对抗问题时仍常落入陷阱。

**阅读价值：**展示具体证据引用与明确拒答相结合的设计，并用人工评价区分回答合理性、引文支持度和真实性，为事实性助手研究提供参考。

**证据与限制：**引用证据只是安全策略的一部分，有引文不代表陈述为真；单次回复难以澄清语境，作者建议未来加入对话澄清。用户研究结果及系统表述属于当时实验，不代表普遍可靠性。

[原文](https://deepmind.google/blog/gophercite-teaching-language-models-to-support-answers-with-verified-quotes)
