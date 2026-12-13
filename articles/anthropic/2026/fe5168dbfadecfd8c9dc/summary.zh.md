---
article_id: fe5168dbfadecfd8c9dc
source_content_hash: b31e4cf9796b324edc836fc6979b83c225a8f7ea30b79798c37e05ee0baf2463
generated_at: '2026-12-13T12:36:02+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b31e4cf9796b324edc83
source_anchor: It scans codebases for security vulnerabilities and suggests targeted
  software patches for human review
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:02+00:00'
  source_content_hash: b31e4cf9796b324edc836fc6979b83c225a8f7ea30b79798c37e05ee0baf2463
  reading_scope: full_text
---

# Claude Code Security：面向防御者的代码安全扫描能力

博客介绍 Claude Code Security，一个集成于网页版 Claude Code 的安全扫描功能，现以有限研究预览形式向 Enterprise 和 Team 客户开放，开源维护者可申请加速访问。与基于已知模式的静态分析不同，它模拟安全研究员的方式理解代码交互和数据流向，发现业务逻辑缺陷和访问控制问题等复杂漏洞。每个发现经多阶段自我验证过滤误报，附严重程度和置信度评分及建议补丁，修复须由开发者人工批准。

**阅读价值：**了解该工具与传统规则式静态分析的区别、多阶段验证流程和人工审批机制；安全团队可据此评估其发现复杂漏洞的能力，开源维护者可申请免费加速访问。

**证据与限制：**该功能处于有限研究预览阶段，仅面向 Enterprise 和 Team 客户。官方报告称团队用 Claude Opus 4.6 在生产开源代码库中发现超过 500 个漏洞，但相关漏洞仍在分类和负责任披露流程中；工具自报的误报过滤效果缺乏独立验证。

[原文](https://www.anthropic.com/news/claude-code-security)
