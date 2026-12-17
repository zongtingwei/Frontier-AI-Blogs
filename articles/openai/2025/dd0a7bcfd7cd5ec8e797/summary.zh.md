---
article_id: dd0a7bcfd7cd5ec8e797
source_content_hash: 9ffcd22353453c58d43942f4b0d1543f219b6b4224ea944666589e7def48bf2e
generated_at: '2026-12-17T05:39:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 9ffcd22353453c58d439
source_anchor: we sometimes encounter people in serious mental and emotional distress
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:39:53+00:00'
  source_content_hash: 9ffcd22353453c58d43942f4b0d1543f219b6b4224ea944666589e7def48bf2e
  reading_scope: full_text
---

# OpenAI 官方说明 ChatGPT 在用户心理危机场景的安全防护设计

OpenAI 博客介绍 ChatGPT 在用户出现严重心理与情绪困扰时的多层防护设计：自 2023 年初起模型被训练不提供自残指令、转向支持性语言并引导求助；美国用户被转介至 988，英国至 Samaritans，其他地区至 findahelpline.com；计划伤害他人的对话会被人工审核团队复核，严重时可能转交执法部门，自残案例目前不转交以保护隐私。博客承认防护在长对话中可靠性会下降，并有本应拦截的内容未被拦截的情况，正针对性改进。GPT-5 与 4o 相比，心理健康紧急场景中的非理想回应减少超过 25%。

**阅读价值：**了解 ChatGPT 官方在自残、自杀意图和伤人风险场景下的分层防护机制、转介资源逻辑、已知的失效模式（长对话防护退化、分类器阈值偏低），以及面向青少年家长控制和紧急联系人等后续规划。

**证据与限制：**内容由 OpenAI 官方自述，防护效果如 GPT-5 的 25% 改进为其自报数据，博客未公布评测细节；所述改进和规划（如 GPT-5 更新、家长控制、接入持证治疗师网络）多为当时进行中或计划中的工作，未给出完成时间。

[原文](https://openai.com/index/helping-people-when-they-need-it-most)
