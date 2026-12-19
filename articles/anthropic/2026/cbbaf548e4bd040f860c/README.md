# Claude 浏览器任务支持保存登录信息

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-18

博客介绍，用户在浏览器任务中登录网站时可选择“Save for next time”，之后由浏览器填写密码，密码字段对 Claude 隐藏。保存的密码默认用 passkey 锁定，每次登录均需批准；设为“Always allow”后，多数情况下无需询问，但 Anthropic 持有加密密钥并能打开密码。该功能当时以 beta 形式在美国 Pro、Max、Ultra 计划逐步推出，适用于网页、Mac、iOS 上 Claude 和 Claude Duet 的云端浏览器（beta）。

### 用途

说明重复登录的自动化方式及两种授权模式的密钥控制差异，便于用户按便利性和密码访问风险选择设置。

### 证据与限制

部分登录信息无法保存，包括许多银行和单点登录服务商；发布时仅限指定美国订阅计划并逐步推出，博客未给出完整支持网站清单。

[原文](https://claude.com/changelog/saved-logins-for-browser-tasks)
