---
article_id: 5f721228af3682c2417b
source_content_hash: 63d6609ee0d1d3f32bf0bbbe1d9a419a0cec47ba8536372b91c2947faf6bb290
generated_at: '2026-12-16T03:45:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 63d6609ee0d1d3f32bf0
source_anchor: a benchmark measuring how well AI agents interpret raw experimental
  data across 100 routine wet-lab tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:53+00:00'
  source_content_hash: 63d6609ee0d1d3f32bf0bbbe1d9a419a0cec47ba8536372b91c2947faf6bb290
  reading_scope: full_text
---

# BioBasicsBench：衡量AI智能体处理日常湿实验分析能力的基准

OpenAI与酶设计公司Ligo联合推出BioBasicsBench，用100个来自科学家真实实验的日常湿实验任务，测试AI智能体解读原始实验数据、发现错误并判断证据是否足以支持结论的能力。任务覆盖蛋白质方法、成像与流式、定量分析、核酸方法与分子克隆五个领域，由未撰写任务的Ligo科学家内部评审、外部博士级湿实验科学家评审及最终内部评审把关。在xhigh推理档位下，GPT-6 Astra平均得分66.7%，GPT-5.6 Sol为43.8%；博客同时展示Astra在假设压过对照、忽略矛盾数据、菌落计数偏高约12%等失败案例。

**阅读价值：**了解湿实验日常分析任务如何被系统评测、评分如何按专家评分细则分配，以及当前模型在图像解读、对照检查和实验上下文运用上的具体短板，可用于模型能力评估设计或判断AI辅助实验数据分析的可靠性边界。

**证据与限制：**结果为官方自报的模型评测数据（37个设置、每任务5次、共18,500次结果），仅反映博客发布时的基准表现；基准基于Ligo提供的数据和专家评分细则，得分高不等于模型能在真实实验室做出可靠判断；博客未涉及湿实验验证或临床结果，且误差范围为95%全任务bootstrap置信区间。

[原文](https://openai.com/index/measuring-how-ai-agents-handle-wet-lab-science)
