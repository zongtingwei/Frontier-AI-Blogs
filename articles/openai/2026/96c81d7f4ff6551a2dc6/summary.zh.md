---
article_id: 96c81d7f4ff6551a2dc6
source_content_hash: 77362dd0d0a263a5708f4bacb16ed77f3ffea2fc4babe10de6022c4bbcaac595
generated_at: '2026-12-15T06:22:10+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 77362dd0d0a263a5708f
source_anchor: GPT-6.2 (November 23) in ChatGPT meets the critical threshold for Cybersecurity
  capabilities and High
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T06:22:10+00:00'
  source_content_hash: 77362dd0d0a263a5708f4bacb16ed77f3ffea2fc4babe10de6022c4bbcaac595
  reading_scope: full_text
---

# GPT-6.2（11月23日版）ChatGPT 系统 Card：安全评估与 Agent 能力报告

报告介绍 2026年11月23日面向 Plus 和 Pro 用户发布的 ChatGPT 聊天版 GPT-6.2。按 Preparedness Framework 评估，该模型达到网络安全 Critical 门槛（如 SEC-Bench Pro 漏洞复现 88.34%、ExploitBench V8 平均能力得分 100%），生物与化学 High 门槛（High 评测中 GPQA Diamond 无工具准确率 95.6%、多选病毒学排除故障 pass@1 58.2%；Critical 评测如 AAV 衣壳包装、SHP2、冠状病毒-ACE2 等未达 Critical），AI 自我改进 High 门槛（内部研究调试 82.21%，超过 GPT-6.2 Astra）。安全方面：生物拒绝评测中严重生物危害 98.7% 不违规、良性生物学仅 97.6% 不过度拒绝；指令层级鲁棒性 99.99%，间接提示注入鲁棒性 99.79%；U18 安全评测多项显著提升（如饮食失调 77.2% 升至 92.9%）；HealthBench Professional 长度调整分 58.4（对比 GPT-6 Sol 55.2），MentalHealthBench 总分 53.31。附录还新增 ChatGPT 内的 Agent 能力评估：在 120 余个消费与办公场景任务中，模型能避免高严重性不当行为，但对抗性评测中失败率相对较高。与 GPT-6.2 Astra/Sol 部署类似的安全保障（监控、Auto-review、确认策略等），并以相同拒绝边界部署。

**阅读价值：**可用于了解 OpenAI 当时对聊天版 GPT-6.2 的能力分级依据、各项内部安全评测方法（静态与多轮越狱、GPT-Red 提示注入、Model Spec 对齐、可监控性等）及具体数值，以及 ChatGPT 中 Agent 能力的安全与对齐评估设计；为比较同代模型（GPT-6 Sol/Luna、GPT-6.2 Astra/Sol）的安全表现提供基准数据。

**证据与限制：**所有评测结果为 OpenAI 自报的内部评测分数；难度评测的错误率不代表生产流量中的实际发生率。多数评测细节引用 GPT-6.2 System Card，本报告仅有图表未见具体数值。HealthBench 与 MentalHealthBench 为基准分数，不构成临床效果证据。历史产品的描述反映报告发布时（2026年11月-12月）的状态。

[原文](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf)
