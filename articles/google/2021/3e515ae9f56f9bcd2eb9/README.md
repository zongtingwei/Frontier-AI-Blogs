# 部分 Google Drive 文件链接将加入资源密钥，管理员需在2021年7月23日前做出决策

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-06-23

博客介绍 Google 将对部分 Drive 文件发布安全更新，在共享链接中加入资源密钥（resource key）。更新应用后，此前未查看过文件的用户需使用含资源密钥的 URL 才能访问；已查看过或有直接访问权限的用户不受影响。管理员可使用 Alert Center 查看受影响范围，并应在2021年7月23日前决定更新如何应用；受影响的终端用户从7月26日起收到通知，可在9月13日前决定文件的处理方式。

### 用途

管理员可评估组织内受影响的用户和文件数量并提前选择应用方式；开发者可确认 Drive API 中 type=domain 或 type=anyone 且 withLink=true（v2）或 allowFileDiscovery=false（v3）的权限项可能需要资源密钥才能访问。

### 证据与限制

教育客户用户默认无法将文件排除在更新之外；个人账户用户可选择移除更新，截止2021年9月13日；YouTube 也同步推出类似更新。

[原文](https://workspaceupdates.googleblog.com/2021/06/drive-file-link-updates.html)
