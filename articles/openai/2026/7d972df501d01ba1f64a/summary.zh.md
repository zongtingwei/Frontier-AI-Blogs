---
article_id: 7d972df501d01ba1f64a
source_content_hash: f7a332646b3a1be1563bd3714a0da930d4e5966513a543cb45bfe591e432cca1
generated_at: '2026-11-13T06:17:26+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 36103b017dbb44
source_anchor: For user-selected findings, it can attempt exploit verification in
  an isolated sandbox without testing production systems.
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑6.1 Sol 帮助 CodeRabbit 加强复杂代码库的安全审查

文章介绍 CodeRabbit 将 GPT‑6.1 Sol 用作安全代理的主要模型，结合其他模型和安全工具，从拉取请求审查延伸到仓库依赖及关联仓库的风险调查。对于用户选定的问题，CodeRabbit Secure 可尝试在隔离沙箱中验证利用方式，并为支持的问题生成修复拉取请求供人工审批；官方案例强调审查独立于代码生成代理，最终发布决定仍由人负责。

**阅读价值：**为工程与安全团队提供跨组件调查、沙箱验证和修复审批相衔接的流程参考，尤其适用于共享库影响多个仓库的情形。

**证据与限制：**覆盖数千仓库和组织属于企业报告，未提供准确率、误报率或修复成功率；利用验证仅为尝试，且不在生产系统中测试。

[原文](https://openai.com/index/gpt-6-1-sol-coderabbit-code-security)
