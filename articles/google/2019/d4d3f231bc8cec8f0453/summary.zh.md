---
article_id: d4d3f231bc8cec8f0453
source_content_hash: b7dfa015a98ad2d1935fe324f73d1df464c78b1113c1aacfe007d1ff0c9d394b
generated_at: '2026-11-16T11:28:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b7dfa015a98ad2d1935f
source_anchor: a new feature built into our password manager that checks the strength
  and security
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:28:28+00:00'
  source_content_hash: b7dfa015a98ad2d1935fe324f73d1df464c78b1113c1aacfe007d1ff0c9d394b
  reading_scope: full_text
---

# Password Checkup 检查已保存密码的泄露、复用与强度

博客介绍当时集成到 Google 密码管理器的 Password Checkup，可检查已保存密码是否涉及已知第三方泄露、跨站复用或强度不足，并提供个性化处理建议。官方报告已发现超过40亿个泄露的用户名和密码，早期 Chrome 扩展下载超过100万次，近半用户收到过密码泄露警告；文章还预告当年稍后将直接在 Chrome 中提供输入密码时的实时保护。

**阅读价值：**可用于理解密码检查的三类风险，并据此安排更换泄露密码、减少跨站复用和增强弱密码的处理顺序。

**证据与限制：**泄露规模、下载量和警告比例均为官方报告，不代表全部网民的风险比例；检查依赖已发现的泄露信息，文中未提供独立准确率评估，Chrome 集成当时仍属预告。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/password-checkup)
