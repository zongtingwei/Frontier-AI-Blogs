# Google Sheets 支持区域小数格式和分号自动导入

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-02-07

博客介绍两项 Sheets 改进：数字键盘的小数键会根据电子表格区域设置插入对应的小数分隔符，例如法国常用逗号；导入 CSV 时，Sheets 会自动识别分号作为列分隔符。后者解决了小数使用逗号、文本分隔使用分号时需要手动指定分隔符的问题。

### 用途

适合跨地区协作和处理本地化 CSV，可减少手动改分隔符及导入后列错位的工作。

### 证据与限制

区域小数分隔符取决于电子表格 locale；公告未说明对所有历史文件或复杂 CSV 边界情况的处理。功能没有管理员控制。

[原文](https://workspaceupdates.googleblog.com/2023/02/expanding-power-of-google-sheets.html)
