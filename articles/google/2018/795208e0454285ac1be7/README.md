# Gmail 附件合规功能改进：按文件内容识别文件类型

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-01-24

博客介绍 G Suite 管理员可使用 Gmail 数据防泄漏（DLP）扫描用户收发邮件。此次针对附件合规（attachment compliance）功能改进：此前搜索自定义文件类型时只扫描 MIME 头中的扩展名，改名扩展名可能漏检；勾选“Also match files based on file format”后还会扫描附件内容以判断文件类型。仅适用于自定义文件类型搜索，Office 文档、视频、图片等类型此前已按内容扫描。

### 用途

帮助管理员配置更严格的附件合规规则，识别被改扩展名的附件，降低数据外泄风险；规则设置可参考 Help Center 文档。

### 证据与限制

仅覆盖若干受支持的文件类型；功能为 G Suite 全版本发布，2018 年 1 月推出，仅影响管理员操作，当时的服务能力不代表现状。

[原文](https://workspaceupdates.googleblog.com/2018/01/improved-attachment-compliance-in-gmail.html)
