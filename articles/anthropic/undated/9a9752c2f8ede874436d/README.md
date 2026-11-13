# Carvana 借助 Claude Tag 将 Slack 告警推进为生产修复

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/undated.md) · [原文存档](original.md) · [English summary](README.en.md)

文章介绍 Carvana 用 Claude Tag 替代两版自建 Slack 机器人，通过团队专属配置包和受限身份接入代码、工单及数据仓库，将告警推进到根因分析、拉取请求、人工审核与上线。团队还自动对比每次发布与发布前一小时的日志基线，并按小时检查流水线和功能开关。案例报告，零售科学频道告警量下降56%，批发平台团队获得答案的用时缩短65%。

### 用途

为团队设计 Slack 内协作运维流程提供具体参考，包括按团队隔离权限、将排障规则纳入版本控制，以及在自动调查与修复流程中保留人工审核。

### 证据与限制

效率和告警降幅来自企业案例自报，未提供完整统计周期、样本规模或对照设计；文中批发平台试用仅描述两周内的五个案例，不能据此保证其他团队的效果或无人审核的修复可靠性。

[原文](https://claude.com/customers/carvana)
