# Momentic 客户案例：用 OpenAI 模型构建自维护软件测试与 AI QA 工程师

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-02

博客介绍 Momentic 基于 GPT-6.2 Sol 和 GPT-6 Luna 构建 AI 测试产品：自维护测试套件可在产品变更后自动更新测试，其 AI QA 工程师 Mo 可对 Web、移动和桌面应用做 bug bash 并复现 bug。据官方报告，2026 年 9 月至 11 月其测试了 120 万次提交，为客户运行超 360 万次测试；其公开基准 QA Bench 上，Mo 找到的已标注 bug 数为 Claude Code 最佳配置的 4.6 倍。

### 用途

了解基于意图而非选择器的 AI 测试架构设计（AI Action、失败分类、自动修复等子代理分工），以及自建公开基准 QA Bench 的评测方法，可为软件测试自动化产品选型和 QA 流程改造提供参考。

### 证据与限制

数据为 Momentic 2026 年 9-11 月自报运营指标；QA Bench 结果仅覆盖四个开源应用、不给源码、限时对比，4.6 倍为该公司自报结果，未经独立验证。

[原文](https://openai.com/business/customer-stories/momentic)
