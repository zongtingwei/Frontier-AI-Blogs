# 用 Claude 3.5 Sonnet 提升 SWE-bench Verified 表现

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-01-06

文章介绍升级版 Claude 3.5 Sonnet 配合简洁提示、Bash 与文件编辑工具，在 SWE-bench Verified 上取得49%的解决率，高于文中此前45%的最佳成绩。作者强调基准评估的是模型与代理框架的整体，并分享绝对路径、唯一匹配字符串替换等工具设计，以及模型通过复现问题、修改代码和运行测试迭代求解的过程。

### 用途

为构建编程代理提供具体接口设计经验，并说明工具描述、防错机制和评测环境为何会显著影响结果。

### 证据与限制

评测限于经人工筛选的五百道任务；长流程成本高，环境问题和隐藏测试影响评分，该实现未提供文件图像查看能力，成绩不等同于通用软件开发可靠性。

[原文](https://www.anthropic.com/research/swe-bench-sonnet)
