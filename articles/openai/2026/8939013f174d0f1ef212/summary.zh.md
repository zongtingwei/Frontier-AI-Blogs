---
article_id: 8939013f174d0f1ef212
source_content_hash: 4793a0c217ba818b80935dd36fa8a8e826aa307274859f8216234d2f93f32ff3
generated_at: '2026-11-13T08:21:16+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6a16e073e9ebe9
source_anchor: Two employee devices in our corporate environment were impacted by
  this attack.
validation: schema, Chinese text, exact source anchor, source version
---

# OpenAI 对 TanStack npm 供应链攻击的响应

OpenAI 报告 TanStack npm 供应链攻击影响了两台员工设备，攻击者从有限内部代码仓库外传了少量凭据材料，涉及应用签名凭据。公司称已隔离系统、轮换凭据并审查签名记录，未发现用户数据、生产系统或已发布软件遭篡改的证据。作为预防措施，官方更换代码签名证书并要求 macOS 应用更新；顶部修订将当时更新截止日期从 6 月 12 日延至 6 月 26 日。

**阅读价值：**可用于复盘开发依赖攻击如何波及签名凭据，以及隔离、凭据轮换、限制公证和客户端迁移之间的响应关系。

**证据与限制：**事件结论来自公司调查披露，“未发现证据”不等于绝对排除影响；正文仍保留旧日期，应结合顶部修订理解，不能作为今天的更新指引。

[原文](https://openai.com/index/our-response-to-the-tanstack-npm-supply-chain-attack)
