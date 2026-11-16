# Google Sheets 新增 SHEET 与 SHEETS 工作表函数

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-02-23

博客介绍，Google Sheets 新增两个用于多工作表结构计算的函数：SHEET(value) 返回指定名称或引用所对应的工作表序号，省略参数时返回公式所在工作表的序号；SHEETS() 返回整个电子表格的工作表总数。新增、删除、移动或重命名工作表时，两者都会重新计算。公告安排自2026年2月23日起逐步向所有 Workspace 客户和个人账户推出，最长需15天显示功能。

### 用途

可在多标签电子表格中获取工作表位置和总数，支持随文档结构变化自动更新的计算。

### 证据与限制

SHEETS() 不接受任何参数，包括工作表范围；传入参数会报错。文中没有提供复杂公式示例或性能评测。

[原文](https://workspaceupdates.googleblog.com/2026/02/two-new-functions-in-google-sheets.html)
