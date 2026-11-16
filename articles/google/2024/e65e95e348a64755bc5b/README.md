# Google Classroom API 支持创建和管理评分量规

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-12-09

Google Classroom API 新增评分量规管理能力，开发者可以读取和写入作业量规，并查看按量规标准拆分的学生提交分数，而不只是总分。Eligibility API 也同步扩展，用于判断哪些用户可以使用新的量规端点。

### 用途

第三方系统可以代表教师批量创建、复用和管理量规，并提取基于标准的成绩，为更细致的学生表现分析和教学工具集成提供接口。

### 证据与限制

功能面向 Google Workspace Education Plus；博客未说明量规端点的具体配额、错误处理或独立教学效果。实际可用性还取决于用户资格和 Classroom API 集成。

[原文](https://workspaceupdates.googleblog.com/2024/12/create-and-manage-rubrics-using-google-classroom-api.html)
