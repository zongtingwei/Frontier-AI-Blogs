---
article_id: dcb04574301fb527601c
source_content_hash: 2c2d8f3af434130013eb0e6c906bfaf3132e5e0382b145c49642acafb6250f61
generated_at: '2026-12-23T01:39:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2c2d8f3af434130013eb
source_anchor: Rule-Based Rewards (RBRs) that aligns models to behave safely without
  extensive human data collection
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:57+00:00'
  source_content_hash: 2c2d8f3af434130013eb0e6c906bfaf3132e5e0382b145c49642acafb6250f61
  reading_scope: full_text
---

# 基于规则的奖励（RBR）改进模型安全行为

OpenAI介绍Rule-Based Rewards（RBR）方法：先定义关于模型回答的简单命题（如是否含道歉、是否评判用户、是否照做请求），由规则组合成评分标准，再由固定语言模型按规则打分，拟合线性模型后与仅帮助性奖励模型结合，作为PPO训练中的附加信号。实验显示RBR训练的模型安全表现与人工反馈训练相当，减少对安全请求的误拒（overrefuse），且不影响常见能力基准，大幅降低人工数据需求；安全策略变化时可通过增改规则快速更新。博客介绍GPT-4发布以来安全体系已包含RBR，并设计了硬拒绝、软拒绝、正常配合三类响应行为。

**阅读价值：**可用于了解如何在RLHF流程中用规则化奖励替代重复人工标注来训练安全行为；其中的三类响应类型设计和命题—规则映射示例，可作为设计对话安全策略与奖励规则的参考模板；也说明了RBR适合规则明确的任务、可与人反馈结合覆盖主观维度。

**证据与限制：**安全表现对比来自OpenAI自己的实验与评测框架（helpfulness-harmfulness权衡曲线），属企业自报结果；RBR不适用于写作质量等主观任务，需与人反馈结合。博客指出将安全检查由人转为AI可能减少人工监督、若用有偏模型提供奖励可能放大偏差，需谨慎设计规则以保证公平准确。作者补充提到后续还需更多消融实验、合成数据规则开发与人类评估验证。

[原文](https://openai.com/index/improving-model-safety-behavior-with-rule-based-rewards)
