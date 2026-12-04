---
article_id: 38a3734ac42b6fd646b7
source_content_hash: 28bca0d3f9a11679aedc40ea14021be198f0921fe2373ce13fb045011b5873dc
generated_at: '2026-12-04T12:15:43+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 28bca0d3f9a11679aedc
source_anchor: It follows your repositories as the code changes and stays on each
  finding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:15:42+00:00'
  source_content_hash: 28bca0d3f9a11679aedc40ea14021be198f0921fe2373ce13fb045011b5873dc
  reading_scope: full_text
---

# Claude Security 持续扫描代码并跟踪修复

博客介绍，Claude Security 当时改为随代码仓库变化持续扫描，无需人工启动，并持续跟踪每项发现直至修复，团队补充的上下文用于判断重要性。发现可通过 API 进入团队工具，产品也可作为 claude.ai 和 Claude Code 的 MCP connector 使用；新增角色权限控制可分别管理项目创建、查看及发现分诊。该版本当时面向 Claude Enterprise 客户公测，由管理员在控制台启用；符合条件的组织可连续两个月每月获最高 25,000 美元免费用量额度，适用于截至 2026 年 12 月 31 日的用量，须遵守完整条款。

**阅读价值：**帮助安全团队规划持续扫描、工具接入、分诊权限及公测成本，而不是只依赖一次性扫描。

**证据与限制：**仅限当时的企业客户公测，额度有期限和条款；博客未给出漏洞检出率、误报率或修复效果验证。

[原文](https://claude.com/changelog/claude-security-continuous-scanning)
