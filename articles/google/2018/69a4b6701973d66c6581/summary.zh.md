---
article_id: 69a4b6701973d66c6581
source_content_hash: a76620dd2987e272e313bb0d5e472590a6aa3b482e5a558f418ee761313dcc32
generated_at: '2026-11-16T12:43:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: a76620dd2987e272e313
source_anchor: Calendar Interop will now use a restricted set of known IPs to communicate
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:21+00:00'
  source_content_hash: a76620dd2987e272e313bb0d5e472590a6aa3b482e5a558f418ee761313dcc32
  reading_scope: full_text
---

# Calendar Interop 改用受限 IP 集合

博客介绍 Calendar Interop（用于在 Google Calendar 与 Microsoft Exchange 之间查询用户忙闲状态）改为使用一组受限的已知 IP 与 Exchange 服务器通信。如此一来，客户可在防火墙上阻止指向本地 Exchange 服务器的所有入站流量，仅放行来自 Calendar Interop 的请求。IPv4 与 IPv6 地址清单见帮助中心文章。

**阅读价值：**管理员可按官方公布的 IP 清单配置防火墙规则，收紧 G Suite 与 Exchange 共存环境的入站访问，提升安全性。

**证据与限制：**影响对象仅为管理员；适用所有 G Suite 版本，1–3天完成全量推出；具体 IP 列表以帮助中心当时的公布为准。

[原文](https://workspaceupdates.googleblog.com/2018/05/calendar-interop-now-uses-restricted.html)
