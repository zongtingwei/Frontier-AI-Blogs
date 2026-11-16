---
article_id: ee22772038614c4bdd52
source_content_hash: 34ad16d4e9aa4c18ebe3ccf95817f9a2a646f822ff4d8e52993f5c8556c1668f
generated_at: '2026-11-16T11:35:37+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 34ad16d4e9aa4c18ebe3
source_anchor: now users can configure their own keys in Gmail, without needing an
  admin.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:36+00:00'
  source_content_hash: 34ad16d4e9aa4c18ebe3ccf95817f9a2a646f822ff4d8e52993f5c8556c1668f
  reading_scope: full_text
---

# Gmail 支持用户自行管理客户端加密硬件密钥证书

博客介绍 Gmail 新增硬件密钥证书管理功能，持有 PIV/CAC 智能卡等硬件密钥的用户可在设置中直接管理数字签名和加密证书，无需再由管理员代为上传加密密钥。管理员仍须先在用户设备上启用并安装 Workspace Hardware Keys 应用；官方说明客户端加密使邮件正文和附件对 Google 服务器不可解读，密钥及访问密钥所用的身份服务由用户方控制。

**阅读价值：**可据此调整硬件密钥部署与证书配置流程，在完成设备端准备后让用户自行维护证书，减少管理员代办环节。

**证据与限制：**当时仅面向具备 Assured Controls 和 Assured Controls Plus 的 Google Workspace Enterprise Plus 客户；用户自行配置仍依赖管理员预先部署应用，文章未提供独立安全测试结果。

[原文](https://workspaceupdates.googleblog.com/2025/06/hardware-key-certificate-management-for-client-side-encryption-in-gmail.html)
