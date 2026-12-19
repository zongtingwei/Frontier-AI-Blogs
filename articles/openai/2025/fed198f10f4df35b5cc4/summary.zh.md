---
article_id: fed198f10f4df35b5cc4
source_content_hash: 161d975cfc2082c41d16bcb16316ed08db78387dcf9fb9e4905aa8029c0fe608
generated_at: '2026-12-19T06:32:11+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 161d975cfc2082c41d16
source_anchor: an autonomous agent that can help developers and security teams discover
  and fix security vulnerabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:32:11+00:00'
  source_content_hash: 161d975cfc2082c41d16bcb16316ed08db78387dcf9fb9e4905aa8029c0fe608
  reading_scope: full_text
---

# OpenAI 发布 Aardvark：基于 GPT-5 的智能体安全研究员

博客介绍 Aardvark，一个由 GPT-5 驱动的自主安全研究智能体，用于发现并修复代码仓库中的安全漏洞。它通过分析完整仓库生成威胁模型、扫描提交级变更、在沙箱环境中验证漏洞可利用性，并借助 Codex 生成补丁供人工审查。当时已在 OpenAI 内部代码库和外部测试伙伴处运行数月，并在“golden”仓库基准测试中识别出 92% 的已知及合成注入漏洞；应用于开源项目后，责任披露的漏洞中有十个获得 CVE 编号。

**阅读价值：**了解该智能体的四阶段工作流程（分析、提交扫描、沙箱验证、补丁生成）及其与传统模糊测试、软件成分分析的区别，可作为评估 AI 安全审计工具能力的参考；安全团队可据此理解沙箱验证如何降低误报、Codex 补丁如何嵌入现有 GitHub 工作流。

**证据与限制：**92% 检出率来自“golden”仓库基准测试，不等同于真实生产环境表现；CVE 编号数字和 1.2% 提交引入漏洞率为官方自报数据；当时产品处于私有测试阶段（后续更新称已更名为 Codex Security 并以研究预览形式推出），具体可用性和性能以官方后续发布为准。

[原文](https://openai.com/index/introducing-aardvark)
