---
article_id: 91bb9d081fcd8dcbcbed
source_content_hash: bb3e2b153cacac067f867568bfbcc3270150760fbfb116b9dd01fa8d696c9baa
generated_at: '2026-11-16T11:38:51+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: bb3e2b153cacac067f86
source_anchor: The service also manages encryption of SDP offers/answers using encryption
  keys that are never made available
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:38:51+00:00'
  source_content_hash: bb3e2b153cacac067f867568bfbcc3270150760fbfb116b9dd01fa8d696c9baa
  reading_scope: full_text
---

# Google Meet 本地 eCDN API 支持保护直播网络信息

博客介绍 Google Meet 的 eCDN On-Premises API，使客户提供的服务以文本标签替代 IP 地址信息，并加密 SDP 握手内容；密钥不向 Google 提供，客户端所需解密在客户网络内完成。该设计让追踪服务无需访问内部 IP 或子网即可优化节点连接，支持敏感环境使用对等协助的直播分发；当时面向所有 Workspace 客户，2025年1月9日起扩展推出，可能超过15天。

**阅读价值：**可为有内部网络信息保密要求的组织评估 Meet 直播部署提供技术参考，明确自建服务、分组标签和密钥管理的作用。

**证据与限制：**需要管理员配置及客户提供配套服务；带宽降低属于原文描述的潜在收益，没有给出实测节省比例或独立安全评估，隐私保证是官方对该架构的说明。

[原文](https://workspaceupdates.googleblog.com/2025/01/google-meet-ecdn-on-premises-api.html)
