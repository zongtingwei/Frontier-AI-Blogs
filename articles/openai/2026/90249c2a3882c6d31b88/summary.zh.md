---
article_id: 90249c2a3882c6d31b88
source_content_hash: 6e2208a4ba4663c143fc2e6102ee0462f014a89444e50633e3dc7360b42141f9
generated_at: '2026-12-16T03:46:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6e2208a4ba4663c143fc
source_anchor: they manipulated model interactions so that protected reasoning could
  be reproduced in forms visible to the requester
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:46:01+00:00'
  source_content_hash: 6e2208a4ba4663c143fc2e6102ee0462f014a89444e50633e3dc7360b42141f9
  reading_scope: full_text
---

# OpenAI 报告并处置一起针对模型推理内容的对抗性蒸馏活动

博客介绍 OpenAI 识别并处置了一场协调式对抗性蒸馏活动：攻击者未破解加密或入侵数据库，而是通过操纵模型交互（如复制一段会话中的加密推理内容并要求另一会话中的模型解密转写）在服务条款之外规模化提取受保护的推理内容。活动最早见于7月第一周，7月24日至25日出现来自逾4000用户、约16000次请求的高峰，关联提示模式活动涉及超过15000用户，OpenAI 于7月28日完成处置。核心活动集群被归因于与 Kimi 开发商 Moonshot AI 相关的个人，但所有操作者是否属于同一行为体尚不明确。

**阅读价值：**了解针对隐藏推理内容的提取攻击手法（如加密推理重放、跨会话/跨模型漏洞）、相应的账户封禁、技术控制与行业情报共享等防御措施，可为设计模型推理保护与滥用监测提供参考。

**证据与限制：**内容为 OpenAI 单方报告，归因结论（涉及 Moonshot AI）由其自行评估且部分行为体身份不明；博客未披露具体技术细节、损失规模或攻击者完整身份，也未附独立验证。文中引用的独立研究者漏洞报告经 OpenAI 确认，但相关缓解与调查仍在进行中。

[原文](https://openai.com/index/disrupting-a-coordinated-model-distillation-campaign)
