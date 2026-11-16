# Gmail 数据防泄漏支持查看敏感内容片段

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-18

博客宣布 Gmail 数据防泄漏（DLP）新增敏感内容片段：触发规则的邮件内容会记录在安全调查工具中，供管理员判断风险、核查误报并选择处理方式。日志详情可查看匹配内容及检测器信息，包括检测器 ID、匹配内容的起始字符位置和长度；存储设置位于管理控制台的数据保护设置中。功能于2025年3月18日起推出，预计1至3天可见。

### 用途

为安全管理员调查具体 DLP 告警提供匹配证据，便于核对规则为何触发并决定后续处置。

### 证据与限制

查看片段需要“查看敏感内容”权限，只有超级管理员能隐藏或取消隐藏日志中的敏感数据；适用资格限于公告列出的版本与产品。原文没有报告误报率下降或泄漏事件减少的实测结果。

[原文](https://workspaceupdates.googleblog.com/2025/03/gmail-data-loss-prevention-sensitive-content-snippets.html)
