# Google Sheets 智能公式纠错

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-04-14

继公式建议之后，Google Sheets 增加了基于上下文的公式纠错，用于发现并改进多类问题，例如 VLOOKUP 错误、范围输入遗漏单元格，以及跨单元格应用公式时未锁定范围。检测到可改进的公式时，建议框会显示替代版本，用户可以接受或拒绝；示例是用 INDEX 与 MATCH 组合反转 VLOOKUP 的列顺序限制。

### 用途

适合检查和调试表格公式，尤其是在查找函数、范围引用和批量填充场景中快速获得可选修正。

### 证据与限制

纠错是建议而非自动替换，用户可关闭；博客未声明建议对所有公式都适用，也未提供准确率或效果评测。功能当时采用延长 rollout，可能超过 15 天才对用户可见。

[原文](https://workspaceupdates.googleblog.com/2022/04/intelligent-corrections-for-formulas-in.html)
