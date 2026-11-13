# Wiz 借助 Claude Code 迁移五万行代码，报告 PDF 处理速度翻倍

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

案例介绍 Wiz 借助 Claude Code，将五万行 Python PDF 库迁移为 Go，以统一不同环境的解析实现并摆脱沙箱开销。团队报告迁移约耗时二十小时，其中开发与测试各十小时；上线初期仍有约百分之一的结果差异，随后通过提取脱敏结构信息迭代修复。文章称新实现的生产处理速度至少翻倍，并介绍了后续 fastText 迁移。

### 用途

展示大型跨语言迁移中结合边界测试、灰度部署和脱敏诊断的具体做法，可供处理敏感数据的工程团队参考。

### 证据与限制

耗时、性能与效率均为企业自报；人工迁移需两三个月及产出提升二十至三十倍属于估计，不能视为通用受控评测结果。

[原文](https://claude.com/customers/wiz)
