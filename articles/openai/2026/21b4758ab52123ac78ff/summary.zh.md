---
article_id: 21b4758ab52123ac78ff
source_content_hash: 8d1d4597075665290bcc831b98412a20e26806b77483ce0f405262f4bfff76ad
generated_at: '2026-12-16T03:45:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8d1d4597075665290bcc
source_anchor: 99% of 325 reviewed tasks were rated safe
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:47+00:00'
  source_content_hash: 8d1d4597075665290bcc831b98412a20e26806b77483ce0f405262f4bfff76ad
  reading_scope: full_text
---

# OpenAI 面向医疗团队的 computer-use agent：评测结果与伙伴应用

博客介绍 OpenAI 面向医疗场景的 computer-use agent，可点击、输入并在 EHR、保险门户等应用间执行多步工作流。官方评测显示，GPT-6 Astra 在 325 项 EHR 收件箱任务中 99% 被评为安全，646 项评估中 93% 被评为 very/extremely helpful；在斯坦福 HealthAdminBench 上得分 94.3%，而成本更低 98% 的 GPT-6 Luna 得分 91.8%。博客还介绍与 CVS Health、Abridge、Cigna Healthcare、Ambience 等机构在授权申请、转诊、出院规划等场景的开发与试点。

**阅读价值：**了解 computer-use agent 在医疗行政与临床工作流中的评测方法、成本数据（如每任务 8.5 美分）和部署方式；开发者可参考 OpenAI API 的 computer use 指南与 CVS 开源的 Agent Kit，机构可了解 HIPAA 合规、审批配置与审计日志等安全控制要点。

**证据与限制：**评测基于官方自报结果与合成患者数据演示；HealthAdminBench 为独立基准但临床安全性评定依赖评审者判断；合作机构案例为开发、试点或特定生产工作流，效果与可用性因机构而异，不能视为普遍临床疗效证据。

[原文](https://openai.com/index/advancing-computer-use-for-healthcare-teams)
