# Google Sheets 借助 Gemini 自动命名表格并支持动态引用

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-08-27

博客介绍在 Google Sheets 中接受“转换为表格”建议后，Gemini 会自动设置表格格式并生成有意义的名称，例如 Project_Status。表格引用可用名称与列名替代单元格坐标，并出现在公式自动补全建议中；增删表格行时，公式引用范围会自动扩展或收缩，从而减少手动维护范围的工作。

### 用途

适合维护持续增删记录的项目状态表或费用表，让汇总公式更易阅读，并减少调整引用范围的操作。

### 证据与限制

需开启智能功能和个性化设置，并具有原文列出的适用订阅；表格建议默认开启，可在工具菜单中关闭。动态范围更新不等于公式逻辑或输入数据必然正确，原文未提供自动命名质量或计算准确率评测。

[原文](https://workspaceupdates.googleblog.com/2025/08/gemini-in-google-sheets-helps-you.html)
