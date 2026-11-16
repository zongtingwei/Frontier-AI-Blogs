---
article_id: 2b1732bbe5323547ea70
source_content_hash: 4f9bff71d98956205b6d08a3e9373fdedc7aa47838b3ec4b91472a0ca5767c8b
generated_at: '2026-11-16T11:42:46+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 4f9bff71d98956205b6d
source_anchor: This new enforcement mode will require third-party extensions to use
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:42:45+00:00'
  source_content_hash: 4f9bff71d98956205b6d08a3e9373fdedc7aa47838b3ec4b91472a0ca5767c8b
  reading_scope: full_text
---

# Trusted Types扩展至Gmail以防护DOM XSS

Google将Trusted Types扩展到Gmail，通过限制DOM API对字符串的使用来降低DOM跨站脚本攻击风险。新强制模式要求第三方扩展在向DOM API赋值时使用typed objects；开发者可移除问题代码、使用safevalues或DOMPurify，或创建Trusted Types policy。

**阅读价值：**适合维护会修改Gmail DOM的Chrome扩展的开发者，用于提前整改代码并减少启用强制策略后的功能中断。

**证据与限制：**该功能没有管理员控制项或终端用户设置，且不保证消除所有网页安全风险。未完成兼容改造的第三方扩展，其DOM操作可能被浏览器阻止。

[原文](https://workspaceupdates.googleblog.com/2024/01/extending-trusted-types-to-gmail.html)
