# Gmail 改进内嵌邮件消息的下载与显示

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2015.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2015-08-31

博客介绍部分第三方邮件客户端会把整封邮件作为 message/rfc822 类型附件嵌入。此前若嵌入消息标记为附件，Gmail 网页界面只显示 "noname.eml" 下载链接而不显示内容；此次更新后，内容处置头为附件的嵌入消息既可内联展开查看，也可作为完整附件下载。

### 用途

帮助用户和 IT 人员理解 Gmail 对 .eml 嵌入邮件的显示与下载行为变化，便于处理来自第三方客户端的转发邮件。

### 证据与限制

官方注明该新功能仅适用于新消息，旧消息不受影响；这是2015年的历史发布说明。

[原文](https://workspaceupdates.googleblog.com/2015/08/download-embedded-emails-in-message-in.html)
