# SMTP 中继服务多项功能增强

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2014.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2014-06-23

博客介绍当时 SMTP relay 服务新增多项功能：管理员可配置多套身份验证规则（如某 IP 始终放行、某 IP 要求 TLS 加密、某 IP 范围要求 SMTP AUTH）；新增基于 Google 应用专用密码的 SMTP AUTH 认证，仅面向已注册 Google Apps 用户；可为每个 IP 或 IP 范围添加文字描述；并可选择启用或停用批准中继的 IP 范围。

### 用途

帮助管理员按 IP 来源精细化设置邮件中继的认证与安全策略，灵活管理接入规则。

### 证据与限制

SMTP AUTH 功能当时仅对已注册 Google Apps 用户开放；功能描述限于公告发布当时。

[原文](https://workspaceupdates.googleblog.com/2014/06/enhancements-to-smtp-relay-service.html)
