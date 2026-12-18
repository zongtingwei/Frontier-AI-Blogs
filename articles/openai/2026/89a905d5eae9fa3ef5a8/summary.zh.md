---
article_id: 89a905d5eae9fa3ef5a8
source_content_hash: c14f76b2381e48b309add6b5172fcd924c04ab9b61454fca92aeda7de082f510
generated_at: '2026-12-18T01:55:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c14f76b2381e48b309ad
source_anchor: 'The Remote Agents Platform turned engineering tasks into API calls:
  teams delegate the work'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:55:10+00:00'
  source_content_hash: c14f76b2381e48b309add6b5172fcd924c04ab9b61454fca92aeda7de082f510
  reading_scope: full_text
---

# iFood 用 Remote Agents Platform 在 15,000 个仓库规模化运行编码代理

博客介绍 iFood 基于 OpenAI 模型 GPT-5.6 Luna 构建内部 Remote Agents Platform，通过 REST API 将编码任务委托到隔离沙箱远程执行，结果以 merge request 返回。平台已完成超过 25,000 次任务，平均每次运行成本 0.04 美元，覆盖 15,000 多个代码仓库；接入该平台的内部安全产品修复漏洞数量与准确度均翻倍以上。工作流由确定性步骤（克隆仓库、发布结果）与沙箱内的代理执行交替组成，并用 Structured Outputs 约束输出以自动判断任务成败。

**阅读价值：**为企业在大规模代码库上部署自动化编码任务提供架构参考：如何设计内部代理运行时、组合确定性步骤与代理执行、以结构化输出验证结果，并把单次运行成本作为架构决策。博客末尾的 Lessons 与 Tips 部分给出可直接借鉴的做法，如通过内部 API 暴露代理能力、每个运行独立沙箱、从高痛点内部用户（此处为安全平台）起步。

**证据与限制：**数据为 iFood 自报的企业内部指标（任务数、成本、修复准确度提升），为官方客户故事中的单方陈述，未经独立验证；漏洞修复“翻倍”指其内部安全平台迁移前后对比，不构成对模型能力的普适评测。模型名 GPT-5.6 Luna 为博客当时所用版本。

[原文](https://openai.com/business/customer-stories/ifood)
