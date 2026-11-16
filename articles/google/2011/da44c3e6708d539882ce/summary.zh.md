---
article_id: da44c3e6708d539882ce
source_content_hash: b1a837a8f25c0284858d4b9688195beff4fdaeca0263b1663bf539fe96526121
generated_at: '2026-11-16T12:59:21+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: b1a837a8f25c0284858d
source_anchor: Gmail now supports ‘Custom From’ and outbound relay connections via
  unsecured port 25
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:59:21+00:00'
  source_content_hash: b1a837a8f25c0284858d4b9688195beff4fdaeca0263b1663bf539fe96526121
  reading_scope: full_text
---

# 通过非加密连接发送 Custom From 邮件

Gmail 当时支持通过未加密的 25 端口使用 Custom From 和出站中继连接。无法支持 SSL/TLS 的设备和服务器可以使用该方式连接 Gmail 服务器，配置新自定义地址邮件连接时选择端口 25。

**阅读价值：**可用于连接不支持 SSL/TLS 的旧设备或服务器，并配置 Gmail 的自定义发件地址连接。

**证据与限制：**该方式使用未加密端口 25，博客未说明安全影响、身份验证细节或投递结果；功能当时面向 Rapid Release 轨道和列出的 Google Apps 版本。

[原文](https://workspaceupdates.googleblog.com/2011/04/send-custom-from-messages-via-unsecured.html)
