---
article_id: 21e886491b30cfff0403
source_content_hash: 2277b552b76cfd7c4229077ffd6a5ffbc604b994c68b0c67c485b2b714494424
generated_at: '2026-12-15T03:53:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2277b552b76cfd7c4229
source_anchor: Introducing computer-use agents, a new healthcare model configuration,
  and new healthcare plugins that work across
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:53:23+00:00'
  source_content_hash: 2277b552b76cfd7c4229077ffd6a5ffbc604b994c68b0c67c485b2b714494424
  reading_scope: full_text
---

# ChatGPT for Healthcare：计算机使用代理、医疗模型配置与插件生态更新

博客介绍 ChatGPT for Healthcare 的三项更新：可跨既有医疗软件执行多步操作的 computer-use agents（含访问控制与审计日志，并与 Abridge、Cigna Healthcare、CVS Health 等机构合作）；改进的可信临床检索，在超过1300份医生盲评中于八个维度（包括事实正确性与安全性）均获得更高评分；以及通过 Responses API 提供的医疗模型配置，其中 GPT-6.2 Astra 在 HealthBench Professional（525项医生编写的任务）上以74.4%的调整后得分排名第一，平均23秒出结果，单次响应成本$1.37（对比 Claude Fable 5.2 的$2.90）。同时新增20多个医疗插件，覆盖临床护理、护理协调与运营场景。

**阅读价值：**帮助医疗机构评估 AI 代理在转诊处理、文档流转等行政与临床工作流中的落地方式；开发者可参考医疗模型配置在 Responses API 中构建带引用的临床检索应用；插件列表和五个示例场景（预约确认、出院随访、院内政策查询、MRI 价格比较、转诊汇总）可作为工作流设计参考。

**证据与限制：**评测分数、响应时间与成本均来自 OpenAI 自报的基准对比，非独立第三方验证或临床结局研究；医生盲评为内部评估；HIPAA 合规要求使用 BAA 覆盖的服务并正确配置安全设置；具体功能可用性以官方当时的发布条件为准。

[原文](https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare)
