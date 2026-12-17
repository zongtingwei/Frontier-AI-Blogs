---
article_id: 14f72d5309838826178b
source_content_hash: 561488b5efce4551386e64e86b0eb763f2d1e06a1a7eaec077c36f989eee123c
generated_at: '2026-12-17T05:37:29+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 561488b5efce4551386e
source_anchor: 该框架面向语音生成和理解进行统一建模，最终实现多模态输入和输出效果。
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:28+00:00'
  source_content_hash: 561488b5efce4551386e64e86b0eb763f2d1e06a1a7eaec077c36f989eee123c
  reading_scope: full_text
---

# 豆包实时语音大模型的端到端对话技术与众测

博客介绍当时随豆包 APP 7.2.0 开放的实时语音大模型，以语音与文本联合建模实现端到端理解和生成，支持情绪承接、复杂声音指令、角色演绎、联网回答、低时延及对话打断。团队外部众测覆盖 270 个话题组、逾 800 通中文数据，整体满意度为 4.36 分，GPT-4o 为 3.18 分，但语种和方言支持仍有限。

**阅读价值：**可用于了解端到端语音系统在预训练、后训练、安全过滤和实时交互上的工程取舍，其分维度众测设计也可作为中文语音对话评估参考。

**证据与限制：**评分来自团队组织的数十名外部测试者，样本限于 10 个城市、21 至 33 岁及指定话题，不能外推为普遍用户结论；当时主要支持中文，仅覆盖少量方言口音，多语种与安全性仍需长期改进。

[原文](https://seed.bytedance.com/zh/blog/%E8%B1%86%E5%8C%85%E5%AE%9E%E6%97%B6%E8%AF%AD%E9%9F%B3%E5%A4%A7%E6%A8%A1%E5%9E%8B%E4%B8%8A%E7%BA%BF%E5%8D%B3%E5%BC%80%E6%94%BE-%E6%83%85%E5%95%86%E6%99%BA%E5%95%86%E5%8F%8C%E9%AB%98)
