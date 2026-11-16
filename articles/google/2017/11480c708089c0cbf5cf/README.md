# 以更智能的防护对抗网络钓鱼：Gmail 与 Safe Browsing 安全系统

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-10-18

博客介绍 Google 应对网络钓鱼（包括针对性更强的鱼叉式钓鱼）的多层防护体系。Safe Browsing 与 Gmail 垃圾邮件过滤器通过自动扫描海量邮件、网页和应用掌握最新钓鱼态势，官方称这些自动化防护显著减少了用户看到的钓鱼邮件数量。当年新增的防护包括：当用户点击已被 Safe Browsing 标记的钓鱼网站链接时，Gmail Android 和 iOS 应用内显示警告；检测可疑附件并交由 Safe Browsing 进一步检查；更新机器学习模型以识别仿冒登录页面和含鱼叉式钓鱼特征的邮件。

### 用途

了解大型邮件服务商如何结合自动化检测、Safe Browsing 标记、附件检查与机器学习识别构建多层钓鱼防护，可作为设计反钓鱼机制的参考。

### 证据与限制

数据（如 Safe Browsing 保护超过 30 亿台设备）为 2017 年官方自报。移动端警告的触发条件明确为用户点击已被 Safe Browsing 标记的钓鱼网站链接。博客为产品宣传性质，未提供独立评测数据。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/fighting-phishing-smarter-protections)
