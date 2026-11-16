# Google Cloud 服务将更换证书颁发机构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2017.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2017-06-02

博客介绍 Google Cloud 服务将逐步改用新的 Certificate Authority，主流 Android、Chrome OS、Windows、macOS 和 iOS 系统及浏览器通常已信任该 CA，因此预计大多数 G Suite 客户不受影响。使用自定义证书信任库且未及时更新的系统可能受到影响，发布不早于 2017 年 6 月 12 日并会持续数月。

### 用途

适合管理员检查自定义证书信任库，确认系统是否包含新的 CA，并按官方 Cloud Platform 博客建议采取行动。

### 证据与限制

“大多数客户不受影响”是官方预期，不是逐个环境验证结果；具体日期可能调整，需监控发布日历。

[原文](https://workspaceupdates.googleblog.com/2017/06/google-cloud-services-are-switching.html)
