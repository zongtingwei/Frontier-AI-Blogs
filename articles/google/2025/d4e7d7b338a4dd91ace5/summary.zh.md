---
article_id: d4e7d7b338a4dd91ace5
source_content_hash: bc9f3a1c2ecff28e0b18253906134b7a8f1c291cd4bdcc4303944daae09adbce
generated_at: '2026-11-16T11:38:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bc9f3a1c2ecff28e0b18
source_anchor: The log contains information on the specific policies applied, when
  access was granted and the reasoning.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:21+00:00'
  source_content_hash: bc9f3a1c2ecff28e0b18253906134b7a8f1c291cd4bdcc4303944daae09adbce
  reading_scope: full_text
---

# Access Evaluation 日志帮助管理员核查 OAuth 应用访问策略

博客介绍新增 Access Evaluation 日志事件，用于解释 API 控制、终端管理、全域委派等策略如何影响用户访问 OAuth 应用，记录具体生效策略、访问获准时间及原因。管理员可据此审查并调整 Workspace 数据共享保护策略，最终用户无需操作；公告称自2025年1月30日起扩展推出，可能超过15天。

**阅读价值：**可用于追查应用访问授权的策略依据，为管理员排查配置问题和审查数据共享权限提供记录。

**证据与限制：**审计与调查工具面向所有 Workspace 客户；安全调查工具仅限 Frontline Standard、Enterprise Standard/Plus、Education Standard/Plus、Enterprise Essentials Plus 和 Cloud Identity Premium。原文未提供安全风险降低的实测结果。

[原文](https://workspaceupdates.googleblog.com/2025/01/access-evaluation-log-event.html)
