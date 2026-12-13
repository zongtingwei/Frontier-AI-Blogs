# Anthropic 日本 BDR 用 Claude Managed Agents 管理日常销售工作流

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-10-16

博客介绍一位 Anthropic 日本团队销售代表如何用 Claude Managed Agents（beta）与 Claude Tag 自动化日常工作：他先在 Claude 中用技能、定时任务和共享文件夹搭建原型，再迁移到 Managed Agents。六个日文名代理各司其职——线索分派（Furiwake）、线索资格审查（Sabaki）、邮件草拟（Henji）、Salesforce 机会更新（Shoudan）、会后跟进（Nokori）和协调员，共享一个记忆库以复用人工修改。作者按周日志估算每周节省约60小时人工，角色转为审阅需人类判断的事项。

### 用途

展示从 Claude 原型到 Managed Agents 部署的完整迁移路径，包括共享记忆库、凭据保管库、按任务分配 Sonnet/Opus 模型与 advisor 策略降低成本等具体做法，可供搭建多代理自动化工作流参考。

### 证据与限制

效率数字为该作者自报估算，基于按人工耗时折算的周日志，非正式评测；Managed Agents 当时处于 beta 阶段，工作流针对其具体销售场景定制，直接复用效果因岗位和工具栈而异。

[原文](https://claude.com/resources/articles/how-an-anthropic-japan-business-development-representative-runs-his-day)
