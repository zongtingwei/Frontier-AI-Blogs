---
article_id: 28e34c5c81d12e818fec
source_content_hash: f2ade1448a17ff0f7e75794c80b94ceac07d80def32ade6e4f55671554ca649f
generated_at: '2026-11-16T15:43:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f2ade1448a17ff0f7e75
source_anchor: experts preferred Gemini 2.5 Pro in 73.2% of these match-ups
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:43:02+00:00'
  source_content_hash: f2ade1448a17ff0f7e75794c80b94ceac07d80def32ade6e4f55671554ca649f
  reading_scope: full_text
---

# LearnLM 团队技术报告：在教学竞技场中评测 Gemini 2.5 Pro

报告介绍 Google LearnLM 团队于2025年5月构建的“教学竞技场”评测：189名教育者盲测角色扮演49个学习场景，与 Gemini 2.5 Pro、Claude 3.7 Sonnet、GPT-4o、ChatGPT-4o 和 OpenAI o3 依次多轮对话，另由206名专家基于25项教学评分表独立评审1333场对决。排除平局后，专家在73.2%的对决中偏好 Gemini 2.5 Pro；在管理认知负荷、激发主动学习、深化元认知、激发好奇心和适应学习者五个维度均排名第一。针对性测试中，Gemini 2.5 Pro 在文本降级改写上年级偏差最小（0.99），与 ChatGPT-4o 同以84.1%准确率按加纳学校2000份学生答案的评分细则打分，并在 Khan Academy 数学错误识别基准上以87.4%居首。报告还指出学生即时偏好与教学法合理性存在分歧：直接扮演学生的教育者将 Gemini 2.5 Pro 与 ChatGPT-4o 并列第一，而独立评审时前者明显胜出。

**阅读价值：**展示了多轮、双阶段盲测的 AI 教学能力评测设计（场景库、25项教学评分表、Elo 排名），可用于借鉴教学类模型评测方法；量化数据可比较各模型在具体教学任务上的表现。

**证据与限制：**结果来自 Google 自报的评测，模型版本为2025年5月前后快照，评测限于49个场景的单次对话快照，未验证长期学习效果；专家评测成本高、场景库覆盖有限；报告明确指出教学能力是否转化为更好学习结果仍需随机对照试验证实。

[原文](https://storage.googleapis.com/deepmind-media/LearnLM/learnLM_may25.pdf)
