---
article_id: 21b4758ab52123ac78ff
source_content_hash: cbcb918d448e5a7147b143f1a9844d402f89bd6f25f32c35550a30dfa2d1f42a
generated_at: '2026-11-18T03:10:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: cbcb918d448e5a7147b1
source_anchor: Healthcare is fragmented, and teams often need to move information
  between systems manually
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-18T03:10:36+00:00'
  source_content_hash: cbcb918d448e5a7147b143f1a9844d402f89bd6f25f32c35550a30dfa2d1f42a
  reading_scope: full_text
---

# OpenAI 介绍面向医疗团队的计算机使用智能体及评测结果

博客介绍计算机使用智能体（computer-use agents）通过点击、输入和跨应用操作，帮助医疗团队完成保险预授权、转诊、出院协调等重复性工作流。官方报告 GPT-6 Astra 在 325 个 EHR 收件箱任务中 99% 被评为临床安全，646 次评估中 93% 被评为非常有用；在 Stanford 的 HealthAdminBench 上，GPT-6 Astra 获得 94.3% 评分，GPT-6 Luna 获得 91.8% 且每任务成本仅 8.5 美分。文中还介绍 CVS Health、Abridge、Cigna Healthcare、Ambience 等机构的应用案例与安全控制措施。

**阅读价值：**可了解医疗场景下计算机使用智能体的具体工作流示例、评测指标与机构部署方式，包括 HIPAA 合规、审批配置、审计日志等安全实践，以及 CVS Health 开源的 Agent Kit。

**证据与限制：**评测由 OpenAI 组织和自报，临床安全性评估基于合成患者数据和评审员判断，非真实临床结果；机构案例多为试点或部署描述，效果数据来自企业自报；博客为产品发布内容，部分能力以演示形式呈现。

[原文](https://openai.com/index/advancing-computer-use-for-healthcare-teams)
