# Alert Center 集成 VirusTotal 威胁上下文

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-07-26

博客介绍了在 Google Workspace Alert Center 中直接显示 VirusTotal 报告增强信息：当告警包含受支持的域名、文件哈希或 IP 地址时，管理员可查看标准报告，付费 VirusTotal 用户可自动获得增强报告。该集成用于进一步调查和处置，不直接负责检测或告警；只有管理员主动请求特定实体报告时，Google 才会向 VirusTotal 分享相关信息。

### 用途

可用于在处理 Workspace 安全告警时补充威胁信誉、时间线、关联 IOC 和威胁图等调查线索。

### 证据与限制

VirusTotal 只是告警之上的调查层，不是检测引擎；增强功能取决于付费订阅和登录状态，且功能仅面向列出的部分 Workspace 版本。打开 VirusTotal 网站继续研究会计入标准配额。

[原文](https://workspaceupdates.googleblog.com/2021/07/virustotal-alert-center-integration-generally-available.html)
