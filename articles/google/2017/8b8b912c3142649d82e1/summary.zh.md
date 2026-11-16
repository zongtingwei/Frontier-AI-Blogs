---
article_id: 8b8b912c3142649d82e1
source_content_hash: 3c062bca9a0682e326b20135f3f266a93a73a09c6f26817ebcb9a8b0251edd8b
generated_at: '2026-11-16T11:27:49+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3c062bca9a0682e326b2
source_anchor: We’re using this knowledge to test new predictive phishing protections
  in Chrome.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:48+00:00'
  source_content_hash: 3c062bca9a0682e326b20135f3f266a93a73a09c6f26817ebcb9a8b0251edd8b
  reading_scope: full_text
---

# 个性化安全检查与 Chrome 预测性钓鱼防护

博客介绍新版 Security Checkup，通过绿勾、黄色或红色感叹号显示账户安全状态，并提供个性化建议。针对钓鱼网站上线后迅速发动攻击、常规扫描可能来不及预警的问题，Google 当时正在 Chrome 中测试实时风险预测，计划在用户向可疑网站输入 Google 密码时增加保护，并进一步扩展至其他已保存密码和使用 Safe Browsing 的应用与浏览器。

**阅读价值：**可为账户安全界面的状态提示和建议设计提供参考，也说明实时风险判断如何补充对已发现危险网站的预警。

**证据与限制：**预测性钓鱼防护当时处于测试阶段，其他密码、应用和浏览器的支持属于扩展计划；文中未披露预测准确率或额外保护的具体实现。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/new-security-protections-tailored-you)
