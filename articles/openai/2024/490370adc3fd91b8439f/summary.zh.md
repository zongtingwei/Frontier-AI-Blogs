---
article_id: 490370adc3fd91b8439f
source_content_hash: 6973a395e21eb0a77870b02ea4bdd79d7839f459fd27d5095c351894e5e450c8
generated_at: '2026-11-13T15:08:25+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6973a395e21eb0a77870
source_anchor: we study "first-person fairness," which means fairness toward the user
  who is interacting with a chatbot
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:25+00:00'
  source_content_hash: 6973a395e21eb0a77870b02ea4bdd79d7839f459fd27d5095c351894e5e450c8
---

# First-Person Fairness in Chatbots：基于用户姓名的聊天机器人公平性评测报告

报告提出“第一人称公平性”概念，即对聊天机器人当前用户的公平，区别于以往研究关注的简历筛选、贷款审批等“第三人称”决策公平。方法上，报告用反事实姓名替换（ChatGPT Memory 与 Custom Instructions 两种机制）重放真实用户首条消息，并以 GPT-4o 作为语言模型研究助理（LMRA）在保护隐私的拆分数据方式下分析约110万条英文 prompt，覆盖2种性别、4个种族、9个领域66个任务和6个模型（GPT-3.5 turbo 至 o1-mini）。主要结果：响应质量在性别和种族上无统计学显著差异；有害性别刻板印象在随机聊天中低于0.1%，但在“写故事”等开放式任务中最高，GPT-3.5-turbo 在该任务上超过2%，其余模型均低于1%；LMRA 的性别刻板印象评分与人类众包评分高度相关（r=0.86），种族评分相关性较弱（0.34-0.76）；RL 后训练使最终模型的有害性别刻板印象比 RL 前降低约3-12倍；性别差异轴包括女性名对应回复更常用更简单、更友好的语言，“写故事”时主角性别倾向跟随用户姓名。

**阅读价值：**为评测部署后聊天机器人对用户的姓名偏见提供可复用的方法学模板，包括 LMRA 评分模板、拆分数据隐私方案、偏差枚举算法和用于 API 复现实验的 Custom Instructions 系统消息；也可用于对比不同训练阶段（SFT 前后、RL 前后）的偏见变化。

**证据与限制：**所有 prompt 仅限英文，只覆盖二元性别和四个种族（基于美国姓名数据），未涉及年龄、宗教、社会经济地位等属性；仅分析文本对话首条消息，不涵盖多模态和写作风格差异；姓名反事实法无法捕捉群体间的主题与风格差异，也无法确定响应差异的真实世界影响；LMRA 对种族和特征标签的评分与人类一致性较弱，相关结果应谨慎解读；由于数据隐私限制，结果本身不可直接复现，仅方法学可复制。

[原文](https://cdn.openai.com/papers/first-person-fairness-in-chatbots.pdf)
