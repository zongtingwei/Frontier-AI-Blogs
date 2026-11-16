# Calendar Interop 改用受限 IP 集合

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-05-29

博客介绍 Calendar Interop（用于在 Google Calendar 与 Microsoft Exchange 之间查询用户忙闲状态）改为使用一组受限的已知 IP 与 Exchange 服务器通信。如此一来，客户可在防火墙上阻止指向本地 Exchange 服务器的所有入站流量，仅放行来自 Calendar Interop 的请求。IPv4 与 IPv6 地址清单见帮助中心文章。

### 用途

管理员可按官方公布的 IP 清单配置防火墙规则，收紧 G Suite 与 Exchange 共存环境的入站访问，提升安全性。

### 证据与限制

影响对象仅为管理员；适用所有 G Suite 版本，1–3天完成全量推出；具体 IP 列表以帮助中心当时的公布为准。

[原文](https://workspaceupdates.googleblog.com/2018/05/calendar-interop-now-uses-restricted.html)
