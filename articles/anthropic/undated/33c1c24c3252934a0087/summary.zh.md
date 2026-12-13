---
article_id: 33c1c24c3252934a0087
source_content_hash: 594eea0450b530d4a2a8125813c4390bcd9acd7c0082ccb247ec6eb8da55ed49
generated_at: '2026-12-13T12:39:35+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 594eea0450b530d4a2a8
source_anchor: Box went from concept to customer-facing document creation capability
  in about a month
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:39:34+00:00'
  source_content_hash: 594eea0450b530d4a2a8125813c4390bcd9acd7c0082ccb247ec6eb8da55ed49
  reading_scope: full_text
---

# Box 通过 Claude Skills API 在其 AI 代理中实现文档创建

Box 介绍其 Box Agent 如何用 Anthropic 的 Skills API 实现文档生成，避免自建分布式代码执行环境。团队在现有 LLM 生产网关上仅新增文件上传和下载两条数据路径，请求按难度路由：Sonnet 负责解析请求和检索 Box 内容，文件生成多用 Opus。结果显示约一个月内上线客户可用功能，测试中将一份合同的管辖地从纽约改为加州约 2 分钟输出全文，且同一素材可生成幻灯片、表格或简报等多种格式。

**阅读价值：**展示企业级 AI 集成模式：如何通过预构建 Skills 复用通用文档生成能力、最小化新增数据路径以简化安全审查，以及按任务难度在 Claude 模型间分配工作的做法，可供在企业内容平台集成文档生成功能时参考。

**证据与限制：**该案例为 Box 与 Anthropic 官方发布，效率与时间数据（如 2 分钟改合同、约一个月上线）为厂商自报，基于个别内部测试，非独立验证。能力描述基于博客发布时的情况。

[原文](https://claude.com/customers/box)
