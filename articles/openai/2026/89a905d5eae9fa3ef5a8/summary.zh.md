---
article_id: 89a905d5eae9fa3ef5a8
source_content_hash: dd561ce83f002b678dd035d7a032604f3ac77a93e29efd6a81a5249c8e6ebaed
generated_at: '2026-11-25T00:46:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: dd561ce83f002b678dd0
source_anchor: the number of vulnerabilities fixed more than doubled
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-25T00:46:58+00:00'
  source_content_hash: dd561ce83f002b678dd035d7a032604f3ac77a93e29efd6a81a5249c8e6ebaed
  reading_scope: full_text
---

# iFood 用 Remote Agents Platform 在 15,000 个代码仓库规模化运行编码智能体

博客介绍 iFood 的 Remote Agents Platform：团队通过 REST API 提交任务，平台在隔离沙箱中远程运行 GPT‑5.6 Luna，完成克隆仓库、智能体执行、发布合并请求的流程，并用 Structured Outputs 按预定义契约校验输出。平台已执行超过 25,000 次任务，平均每次运行成本 0.04 美元；其内部安全平台迁移后，修复漏洞的数量与准确性均翻倍以上，覆盖 15,000 多个代码仓库。

**阅读价值：**展示如何以内部 API 层统一各团队的智能体执行基础设施，可用于参考沙箱隔离、确定性步骤与智能体执行结合、结构化输出校验、按运行成本做架构决策等规模化自动化实践。

**证据与限制：**数据来自 OpenAI 客户案例页面及 iFood 团队自述（如修复准确率翻倍），为企业自报结果，未经独立验证；'GPT‑5.6 Luna' 模型名称与性能平衡判断均为博客当时表述；成本与效果基于 iFood 特定场景，适用性因组织而异。

[原文](https://openai.com/business/customer-stories/ifood)
