---
article_id: cffe713a9de0bbe71acc
source_content_hash: 93894918127aceacd2380709c6a674fe0e1a0dec44a506451f8cc9ec692fdc89
generated_at: '2026-12-04T12:16:59+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 93894918127aceacd238
source_anchor: inside your network, close to your internal services, your toolchains,
  and your security controls
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:16:58+00:00'
  source_content_hash: 93894918127aceacd2380709c6a674fe0e1a0dec44a506451f8cc9ec692fdc89
  reading_scope: full_text
---

# Claude Code 支持自托管运行环境

博客介绍，self-hosted environments 可让 Claude Code 会话运行在用户自有基础设施中，设置入口位于管理员设置。会话仍从网页、移动端、桌面端或 routine 启动，但实际运行在用户网络内，靠近内部服务、工具链和安全控制。官方当时仍建议多数企业使用免运维的托管服务；自托管适合有网络、工具或合规要求且能承担部署维护的团队。该功能在 Team 和 Enterprise 上公开测试，默认关闭，且不向采用 zero data retention 的组织提供。

**阅读价值：**帮助需要在自有网络内连接内部系统并满足合规要求的团队评估部署方式，同时明确自托管所需的运维责任。

**证据与限制：**公开测试不等于普遍可用，原文未提供支持的基础设施、成本、性能或服务保障；zero data retention 组织当时不能使用，多数企业仍被建议采用托管方案。

[原文](https://claude.com/changelog/claude-code-self-hosted-environments)
