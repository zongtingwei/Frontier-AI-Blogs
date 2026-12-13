# Claude 开发者平台推出三项高级工具使用功能

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-11-24

博客介绍 Claude 开发者平台的三个 beta 功能：Tool Search Tool 让 Claude 按需搜索工具定义以节省上下文窗口，官方示例显示 50+ 工具场景下上下文占用从约 72K tokens 降至约 8.7K；Programmatic Tool Calling 让 Claude 在沙盒代码执行环境中用 Python 编排多次工具调用，仅最终结果进入上下文，官方测试称复杂研究任务平均 token 用量从 43,588 降至 27,297；Tool Use Examples 允许在工具定义中附示例调用，官方测试称复杂参数处理准确率从 72% 提升至 90%。

### 用途

可用于理解并应用这三个功能的启用方式与适用场景：工具定义超 10K tokens 或工具库较大时用 Tool Search Tool；多步依赖调用、大数据集聚合时用 Programmatic Tool Calling；参数结构复杂、可选参数多时用 Tool Use Examples。文中还给出分层使用与配置建议。

### 证据与限制

各项数据均来自 Anthropic 内部测试与自报评测结果，属官方报告，未见第三方复现；功能发布时为 beta，采用需添加 beta header，实际效果因任务与工具库而异。

[原文](https://www.anthropic.com/research/advanced-tool-use)
