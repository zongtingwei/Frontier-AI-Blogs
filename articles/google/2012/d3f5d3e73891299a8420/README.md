# Google Apps 故障排查工具箱

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2012.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2012-10-09

Google Apps Toolbox 是面向 Google Apps 用户的故障排查工具集合。CheckMX 检查域名公开 DNS 记录中的常见 MX 配置错误，Messageheader 分析邮件头以查找投递延迟原因，LogAnalyzer 则分析本地日志并解释 ChromeOS 设备及多种迁移、同步和目录工具的错误。

### 用途

管理员可用 CheckMX 排查邮件域名配置，用 Messageheader 定位投递延迟，并用 LogAnalyzer 分析指定产品的本地日志，从而缩小故障范围。

### 证据与限制

工具主要针对列出的 DNS、邮件头和本地日志问题；博客没有提供诊断准确率、自动修复能力或完整操作流程。

[原文](https://workspaceupdates.googleblog.com/2012/10/troubleshooting-tools-for-google-apps.html)
