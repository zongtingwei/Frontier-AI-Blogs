# Gmail 要求验证过滤器转发与自动转发地址

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2010.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2010-05-19

博客宣布 Gmail 当时开始要求：在设置转发邮件的过滤器或自动转发时，需验证用户确实有权限向目标地址转发，类似“自定义发件人”功能的地址验证。Premier 和 Education 版用户可豁免三类地址：本域名、本域名子域名，以及作为 Google Apps 账户一部分配置的域名别名；其他情况会向目标地址发送验证邮件。Email Settings API 配置转发时，需验证而未验证的地址将导致设置失败。

### 用途

帮助管理员理解当时 Gmail 转发验证规则、各版本豁免条件，以及邮件列表和 Email Settings API 场景下的处理方式。

### 证据与限制

为2010年5月的历史政策变更公告，适用版本为 Standard、Premier、Education 和 Partner Edition，支持 Gmail 全部语言，不代表当前的验证规则。

[原文](https://workspaceupdates.googleblog.com/2010/05/gmail-now-requires-verification-of.html)
