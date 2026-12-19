---
article_id: 3d7b9aab56c8f4fe22c0
source_content_hash: 6911832652c9f8aaf448fea30b7687e6e9c52f77037b7a19a5d94892ff71448a
generated_at: '2026-12-19T06:31:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6911832652c9f8aaf448
source_anchor: a new open benchmark for measuring how AI systems respond in realistic
  mental health conversations
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:31:02+00:00'
  source_content_hash: 6911832652c9f8aaf448fea30b7687e6e9c52f77037b7a19a5d94892ff71448a
  reading_scope: full_text
---

# MentalHealthBench：与80余名心理卫生专家共建的AI心理健康对话开放评测基准

博客介绍 OpenAI 与来自22个国家、19种语言的80余名持证心理学家和精神科医生共同构建的开放基准 MentalHealthBench。基准使用隐私保护技术生成的合成对话，覆盖成人、13-17岁青少年、照护者和临床医生四类用户及多种语言地区，按急性程度分为非急性、高急性与紧急三类。每段对话由至少三名专家审阅，产出权重为-10至+10的评分标准，再用自动评分器 GPT-5.6 Sol 按专家标准评估各模型回复，总 分可分解为十个行为维度，如安全性和恰当获取上下文。

**阅读价值：**为研究者提供可复用的开放评测工具与方法，可据此自行运行评估、定位模型在心理健康对话各行为维度上的具体短板，并参考专家共识式评分标准的设计方式构建类似基准。

**证据与限制：**基准使用合成对话，其场景配比不代表 ChatGPT 真实使用频率；青少年用户通过系统消息声明年龄的方式可能无法覆盖各产品全部防护机制。自动评分依赖 GPT-5.6 Sol，评测结果为官方自报，不能等同于真实临床效果，ChatGPT 也明确不替代专业治疗。

[原文](https://openai.com/index/introducing-mentalhealthbench)
