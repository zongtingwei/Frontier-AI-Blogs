---
article_id: e4edbb4dc4851c4976dc
source_content_hash: b0b04bf5744f5b9f742b3828052c16cccabc191207ebc0f40015db58cbc5e7e8
generated_at: '2026-12-04T12:15:51+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: b0b04bf5744f5b9f742b
source_anchor: our real-time safeguards that screen individual requests to assess
  whether they might cause harm
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:50+00:00'
  source_content_hash: b0b04bf5744f5b9f742b3828052c16cccabc191207ebc0f40015db58cbc5e7e8
  reading_scope: full_text
---

# Enterprise Frontier Safeguards 开放公测

博客介绍，Enterprise Frontier Safeguards（EFS）当时面向符合条件的企业客户开放公测，以自动安全监控识别跨多个请求的滥用模式，弥补单个请求分类器难以发现协同攻击的不足。系统在客户控制的基础设施上分析数据，并生成不含输入输出的 Safety Case，可经云存储或 API 读取并接入安全信息与事件管理系统。自带存储生效后，官方承诺零数据保留、无运营方人工审阅，且输入输出仅用于自动安全监控，不用于模型或分类器训练。

**阅读价值：**可供遗留 ZDR 客户评估跨请求攻击监测与数据控制方案，并规划自有存储、访问策略、审计日志、客户密钥和 Safety Case 告警集成。

**证据与限制：**保障仅在自有 bucket 生效后成立；Claude Platform 新桶通常需约10分钟也可能更久，此前数据可能进入 Anthropic 管理的存储，Amazon Bedrock 接入自有 S3 前由 AWS 留存提示和响应副本。公测仅覆盖 Claude Platform 的 Messages API，不覆盖代码执行容器或 Files API 上传，不支持 Batch API 和 Claude Managed Agents；仅限组织内部使用，适用平台为 Claude Platform、Claude Platform on AWS、Amazon Bedrock 和 Claude on Google Cloud，Microsoft Foundry 当时尚待支持，启用 HIPAA readiness 的组织不能使用。客户按所选平台使用自有 Amazon S3 或 Google Cloud Storage，并承担读写、密钥操作、存储及适用网络传输费用。

[原文](https://claude.com/changelog/enterprise-frontier-safeguards-is-now-available-in-beta)
