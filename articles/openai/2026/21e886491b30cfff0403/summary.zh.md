---
article_id: 21e886491b30cfff0403
source_content_hash: eca897a390ff532a2557d11f4d98ddaadff04094e0202b6ea70d6e97fa75610c
generated_at: '2026-11-25T00:47:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: eca897a390ff532a2557
source_anchor: It earned a length-adjusted score of 74.4%, 6.3 percentage points ahead
  of the highest-scoring non-OpenAI system
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:47:11+00:00'
  source_content_hash: eca897a390ff532a2557d11f4d98ddaadff04094e0202b6ea70d6e97fa75610c
  reading_scope: full_text
---

# ChatGPT for Healthcare 更新：计算机使用代理、临床搜索与插件生态

博客介绍 ChatGPT for Healthcare 的三项更新：计算机使用代理可在现有医疗软件间执行多步骤工作（如处理转诊、跨系统移动文档），并提供访问控制与审计日志；可信临床搜索改进了医学证据的查找、评估与引用，在超过1300次医生盲评中，更新版在事实正确性、安全性等全部八个维度评分更高；Responses API 推出医疗模型配置（含 GPT‑6.2 Astra 和 GPT‑6.2 Sol），Astra 在 HealthBench Professional（525项医生编写任务）上以74.4%的长度调整得分排名第一，平均23秒给出回复，每响应 API 成本1.37美元。另新增20多个医疗插件，并通过示例展示预约确认、保险资格核查、出院随访等用法。

**阅读价值：**帮助医疗团队了解如何在统一平台上整合 EHR、医院政策与支付方系统信息；开发者可参考医疗模型配置的基准成绩、响应速度与成本数据选型；示例提示词展示了多插件组合在护理协调、转诊管理等场景的具体用法。

**证据与限制：**评测成绩来自 OpenAI 自报的基准测试与盲评，HealthBench Professional 评估的是问答与文档起草能力，不等同于临床结果改善；基准在最高推理设置下进行，实际部署效果可能不同；HIPAA 合规工作流需通过 BAA 及相应安全设置，内容不用于模型训练；插件可用性以当时博客描述为准。

[原文](https://openai.com/index/more-ways-to-move-care-forward-with-chatgpt-for-healthcare)
