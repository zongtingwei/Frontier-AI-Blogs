---
article_id: 1eff8de1aaff19b882ff
source_content_hash: 28fc5bf1afdbe8878f8cf5a712da107b18bf1d36f6d65fb6b0c3926a34990d99
generated_at: '2026-11-16T11:10:07+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 28fc5bf1afdbe8878f8c
source_anchor: enforce 2-Step Verification (2SV) using hardware security keys
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:10:06+00:00'
  source_content_hash: 28fc5bf1afdbe8878f8cf5a712da107b18bf1d36f6d65fb6b0c3926a34990d99
  reading_scope: full_text
---

# GCPW 支持 FIDO2 实体安全密钥作为第二因素

Google Credential Provider for Windows (GCPW) 更新后支持符合 FIDO2 标准的实体安全密钥作为身份验证第二因素，管理员可在 Windows 登录界面强制使用硬件安全密钥执行两步验证 (2SV)。用户也可通过附近蓝牙连接的移动设备上的通行密钥完成第二因素验证。

**阅读价值：**组织可据此在 Windows 登录环节强制硬件安全密钥两步验证以提升安全性；此功能无终端用户设置，需管理员在帮助中心了解强制 2SV 的部署方式。

**证据与限制：**博客介绍 2026 年 7 月 13 日起分批推送（最多 15 天）时的功能状态；面向所有 Google Workspace 客户，推送节奏为当时官方报告。

[原文](https://workspaceupdates.googleblog.com/2026/07/google-credential-provider-for-windows-now-supports-FIDO2-compliant-physical-security-keys-as-a-second-factor-for-authentication.html)
