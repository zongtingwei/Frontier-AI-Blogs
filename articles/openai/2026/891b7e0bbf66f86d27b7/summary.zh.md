---
article_id: 891b7e0bbf66f86d27b7
source_content_hash: 42e091319a3432df6d47f5c17eb28ccccf0489b63410036d21330f7fc8049fad
generated_at: '2026-12-18T01:55:28+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 42e091319a3432df6d47
source_anchor: helping applications and agents make near real-time decisions from
  text, images, and structured inputs up to 10x faster
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:28+00:00'
  source_content_hash: 42e091319a3432df6d47f5c17eb28ccccf0489b63410036d21330f7fc8049fad
  reading_scope: full_text
---

# OpenAI 发布 Decisions API：面向应用的快速低成本决策接口

博客介绍 OpenAI 正式发布 Decisions API，基于 GPT-6 Luna，通过 Responses API 实现最高 10 倍于 GPT-6 Luna 的近实时决策速度，适用于有边界答案的分类、路由和下一步动作判断。开发者定义问题与允许答案，提供文本、图片或原生 JSON 上下文，API 返回三种答案类型：predicate（0 到 1 的概率）、choice（预定义选项及概率和置信度）和 score（按评分档位加权平均的分数）。相比公测阶段新增 GPT-Live 原生集成、缓存输入定价、美欧推理驻留、每请求最多 400 个问题（此前上限的两倍），以及亚洲多个区域扩容。定价为每百万输入 token 0.10 美元，缓存输入每百万 0.01 美元，仅按输入 token 计费，无输出 token 费用。

**阅读价值：**帮助开发者构建低延迟、低成本的实时决策功能：可用于交易描述分类、客服坐席路由与升级判断、GPT-Live 语音会话中的表情或澄清决策；博客提供 predicate/choice/score 三种答案类型的选择指南、Decisions Playground 入口和开发者文档链接，可直接按定价表估算成本。

**证据与限制：**性能数据（10 倍加速）为 OpenAI 自报，与 GPT-6 Luna 通过 Responses API 对比；定价与可用区域（美国、欧盟、部分亚洲区域）以博客发布时的官方定价指南为准；GPT-Live 演示有时间限制，具体利率与缓存细节需查阅开发者文档确认。

[原文](https://openai.com/index/decisions-api)
