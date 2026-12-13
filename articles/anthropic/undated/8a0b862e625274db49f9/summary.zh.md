---
article_id: 8a0b862e625274db49f9
source_content_hash: 67b3f5214b145c8c8410b09d4993b01284e371b2f4af176d25d7edc0ca11bc12
generated_at: '2026-12-13T12:39:08+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 67b3f5214b145c8c8410
source_anchor: more than 100 merged pull requests per day, a volume that Schäfer noted
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:07+00:00'
  source_content_hash: 67b3f5214b145c8c8410b09d4993b01284e371b2f4af176d25d7edc0ca11bc12
  reading_scope: full_text
---

# Delivery Hero 用 Claude 构建自主软件交付代理 Herogen 的案例

案例博客介绍 Delivery Hero 基于 Google Cloud 上的 Claude 搭建统一 AI 平台，通过 LiteLLM 代理为数千名工程师提供模型选择，并构建了以 Claude Opus 4.5 为主要编码模型的自主软件交付代理 Herogen。官方报告称 Herogen 每日合并超过 100 个 PR（约占全部 PR 的 9%），工单成功率达 85%，多数仅需零到一次开发人员交互；跨数百个代码库的修改从数天缩短到分钟级。代理由 Claude 和 Gemini 组成的"代理评审团"先行审查，再由人工最终把关。

**阅读价值：**了解大型分布式工程组织如何在多云工具环境下统一 AI 模型接入，以及自主编码代理在 Jira 任务领取、编码、测试、PR 提交流程中的具体架构设计与多模型交叉评审做法，可作企业落地智能体工程流程的参考。

**证据与限制：**数据为企业自报的官方客户案例，未经独立审计；效果基于 Delivery Hero 特有的代码库与工作流，不保证在其他组织可复现；2026 年目标（如五分之一 PR 由代理完成）为规划而非已实现结果。

[原文](https://claude.com/customers/delivery-hero)
