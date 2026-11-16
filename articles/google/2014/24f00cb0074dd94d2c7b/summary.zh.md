---
article_id: 24f00cb0074dd94d2c7b
source_content_hash: 719a04262c9ae5ad587ca736a4a9b63ff5069b188d6656d00993dbede16055b6
generated_at: '2026-11-16T12:53:19+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 719a04262c9ae5ad587c
source_anchor: We’re providing an API so that extensions can support a variety of
  enrollment protocols
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:53:18+00:00'
  source_content_hash: 719a04262c9ae5ad587ca736a4a9b63ff5069b188d6656d00993dbede16055b6
  reading_scope: full_text
---

# Chrome 设备客户端证书管理功能简化

博客宣布为 Chrome 设备推出便捷的客户端证书配置与管理方式，适用于需要证书访问 EAP-TLS 802.1x WLAN、有线网络及双向 TLS 保护网页资源的组织。官方提供 API 供扩展支持多种注册协议和工作流，并保证私钥由 TPM 支持、不离开设备。扩展可通过管理控制台推送，EAP-TLS 网络配置也可在控制台指定。

**阅读价值：**IT 管理员可了解通过管理控制台批量部署客户端证书及 EAP-TLS 网络配置的机制，以及扩展 API 支持的注册工作流。

**证据与限制：**私钥 TPM 保护与不离设备的保证基于当时（2014年9月）的官方报告，具体支持的注册协议未在博客中列出。

[原文](https://workspaceupdates.googleblog.com/2014/09/managing-client-certificates-on-chrome.html)
