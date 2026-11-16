# 在 Cloud Search 排名中使用文档热度

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-04-18

Cloud Search 排名开始考虑文档热度：被大量用户点击的文档会在整体搜索结果中获得更高优先级。博客称，这有助于优先展示与查询匹配且更常用的文档，从而减少寻找相关资料所需的时间和操作。

### 用途

适合管理员和搜索集成开发者利用用户点击行为改善结果排序，帮助用户更快发现常用文档。

### 证据与限制

功能默认启用；通过 Cloud Search Query API 使用时必须采用默认搜索结果重定向 URL。可用范围取决于 Cloud Search 和 Google Workspace 版本，多个版本及 G Suite Basic、Business 不支持。

[原文](https://workspaceupdates.googleblog.com/2022/04/document-popularity-cloud-search-rankings.html)
