---
article_id: 0532f8dfbe8ab462e488
source_content_hash: 5c57d6c3dc68dc45daf841ec83670b6abe890578311b8e259a729910c0564e8a
generated_at: '2026-11-16T11:37:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 5c57d6c3dc68dc45daf8
source_anchor: based on a user’s identity and the context of the request (location,
  device security status, IP address).
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:58+00:00'
  source_content_hash: 5c57d6c3dc68dc45daf841ec83670b6abe890578311b8e259a729910c0564e8a
  reading_scope: full_text
---

# NotebookLM 支持管理员配置情境感知访问策略

博客宣布管理员可为 NotebookLM 和 NotebookLM Plus 配置情境感知访问（Context-Aware Access，CAA）策略，在两者成为具有企业级数据保护的 Workspace 核心服务后补充访问控制。策略依据用户身份及请求情境设置不同访问级别，情境包括位置、设备安全状态和 IP 地址，无需 VPN 即可按组织政策细化访问。公告称快速发布和定期发布域当时均已可用。

**阅读价值：**可供管理员规划 NotebookLM 的条件访问规则，例如结合设备安全状态和请求位置决定是否允许访问组织资源。

**证据与限制：**CAA 当时适用于 Enterprise Standard 和 Plus、Education Standard 和 Plus、Enterprise Essentials Plus、Frontline Standard 及 Cloud Identity Premium。原文未提供部署测试、安全效果指标或具体策略示例。

[原文](https://workspaceupdates.googleblog.com/2025/03/context-aware-access-notebooklm-.html)
