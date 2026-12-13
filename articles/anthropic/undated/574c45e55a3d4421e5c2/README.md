# Wiz 用 Claude Code 迁移 5 万行 Python 库至 Go 的案例

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

云安全公司 Wiz 的 DSPM 团队此前依赖沙箱内运行 pypdf 在 Go 环境解析 PDF，性能受限且结果不一致。工程师 Levin 在 Claude Code 辅助下，用约 20 小时（10 小时开发加 10 小时测试）将 5 万行 Python 库迁移为 18,413 行 Go 代码，而人工预估需 2-3 个月。上线后 PDF 处理速度提升至少 2 倍，团队还用“多态零知识调试”在不接触客户数据的情况下修复了 20-30 个问题，并两天内将 2 万行 fastText C++ 库迁至 Go。

### 用途

了解大型代码库语言迁移的实操流程，包括功能开关灰度上线、针对敏感数据的脱敏调试方法，以及在缺乏成熟语言库时用 AI 编码工具替代高成本人工迁移的可行路径。

### 证据与限制

数据来自 Wiz 团队自述的客户案例（Anthropic 官方发布），迁移耗时、2 倍性能提升和 20-30 倍产出为该团队估计或自报，未经独立验证；效果依赖具体代码库和团队使用方式，不保证在其他项目中可复现。

[原文](https://claude.com/customers/wiz)
