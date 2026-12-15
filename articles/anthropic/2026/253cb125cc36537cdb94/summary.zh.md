---
article_id: 253cb125cc36537cdb94
source_content_hash: 15a2e5789d60d279b64c8817caa6bf04854522d549e12b0e4f63cafed33d3e68
generated_at: '2026-12-15T03:52:59+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 15a2e5789d60d279b64c
source_anchor: When we asked 15 of our forward deployed engineers about their recent
  deployments, 14 said
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T03:52:59+00:00'
  source_content_hash: 15a2e5789d60d279b64c8817caa6bf04854522d549e12b0e4f63cafed33d3e68
  reading_scope: full_text
---

# Anthropic：企业级 Agent 生产就绪所需的七项基础设施及首周申请清单

博客介绍，Anthropic 前沿部署工程师认为企业 Agent 项目延误多源于数据、访问权限和基础设施而非 Agent 本身：15 名工程师中 14 人表示开工时所需基础设施未就绪，个别项目仅数据访问就耗时约五个月。文章以制造业应付账款发票异常处理 Agent 为例，列出生产就绪所需组件——后端访问与容量、测试用例 schema 与数据接入、MCP 网关、Agent 运行时、可观测性平台、评测 harness 和发布 CI/CD 流水线，并给出各组件缺失时的后果、首周申请清单、责任划分建议，以及原型阶段等可省略全套基础设施的情形。

**阅读价值：**可用于规划企业 Agent 项目的首周基础设施申请、跨团队责任划分与评测环境搭建，避免在首次评测时才发现缺项；表格和自检问题可直接作为项目启动核查清单。

**证据与限制：**内容基于 Anthropic 部署团队经验和自报调查数据（15 名工程师），属于实践建议而非系统实证研究；不涵盖安全合规细节，具体实施方式因组织而异。

[原文](https://claude.com/resources/articles/dont-let-infrastructure-slow-down-your-agent-build)
