---
article_id: efaf8ecbfa354292dacd
source_content_hash: d6fecb6fc7d9174d478e4d6364c3ee2874a51911380bcd3ef12b2e025a0d93a5
generated_at: '2026-11-16T11:35:14+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d6fecb6fc7d9174d478e
source_anchor: When Google Workspace gets a signal to revoke a session, the user's
  session is automatically invalidated
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:13+00:00'
  source_content_hash: d6fecb6fc7d9174d478e4d6364c3ee2874a51911380bcd3ef12b2e025a0d93a5
  reading_scope: full_text
---

# Google Workspace 封闭测试 SSF 安全信号接收与会话撤销

博客介绍，Google Workspace 正实现 SSF Receiver，以接收 CAEP 信号，参与 OpenID Foundation 推动的安全平台跨系统标准化通信。封闭测试以会话撤销为示例：收到撤销信号后自动使用户会话失效，旨在缩短潜在受入侵会话的访问时间；当时面向 Enterprise Plus 客户及感兴趣的安全平台合作方征集测试申请，并计划分批接入。

**阅读价值：**为管理员和安全平台提供跨系统会话撤销的集成参考，可据此评估向 Workspace 传递 CAEP 信号的测试需求。

**证据与限制：**当时处于封闭测试，提交申请不保证获准参与，客户资格列为 Enterprise Plus，且无终端用户设置；原文未提供响应时延或安全事件减少的测量结果。

[原文](https://workspaceupdates.googleblog.com/2025/09/enhancing-security-outcomes-shared-signals-framework-beta.html)
