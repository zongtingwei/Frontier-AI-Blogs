---
article_id: 22404f1913aefe6fa3e6
source_content_hash: 337b70802591e404cbc158e36dd8c51dcb8ac9dd8a1ca0fa54e5f40bde946a50
generated_at: '2026-12-21T01:47:50+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 337b70802591e404cbc1
source_anchor: Customers with a sustained level of tokens per minute (TPM) usage on
  GPT‑4 or GPT‑4 Turbo can request access to provisioned throughput
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-21T01:47:50+00:00'
  source_content_hash: 337b70802591e404cbc158e36dd8c51dcb8ac9dd8a1ca0fa54e5f40bde946a50
  reading_scope: full_text
---

# OpenAI 推出面向 API 企业客户的企业级新功能

博客介绍面向 API 企业客户的新功能：安全方面新增 Private Link 与原生多因素认证（MFA），此前已有 SOC 2 Type II、SSO、AES-256 静态加密、TLS 1.2 传输加密、基于角色的访问控制，并为需要 HIPAA 合规的医疗公司提供 BAA。管理方面推出 Projects 功能，可将角色和 API 密钥限定到具体项目、限制可用模型、设置用量和速率上限，项目所有者还可创建不绑定个人用户的 service account API 密钥。Assistants API 方面，file_search 每个助手可摄入最多 10,000 个文件（此前为 20 个），支持多线程并行查询、增强重排序与查询改写，新增流式响应、vector_store 对象、每次运行的 token 上限控制、tool_choice 参数以及对 gpt-3.5-turbo-0125 微调模型的支持。成本方面，GPT-4 或 GPT-4 Turbo 的持续 TPM 用户可申请 provisioned throughput 获 10–50% 折扣，Batch API 以半价异步运行非紧急任务并在 24 小时内返回结果。

**阅读价值：**帮助开发者与企业管理员了解当时可用的安全合规配置（Private Link、MFA）、多项目权限与用量管控方法，以及通过 Batch API 和 committed throughput 降低推理成本的具体途径，可用于评估是否采用相应 API 功能。

**证据与限制：**内容反映博客发布时（2024 年）的功能状态，具体折扣比例、速率限制和文件数量上限以当时官方文档为准；折扣需满足持续 TPM 用量并申请，Batch API 仅适用于 24 小时内返回结果的非紧急工作负载。

[原文](https://openai.com/index/more-enterprise-grade-features-for-api-customers)
